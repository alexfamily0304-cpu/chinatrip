-- 여행 동료끼리 준비물과 경비를 맞추는 저장소 (Supabase SQL Editor 에서 한 번 실행)
-- 내용은 앱에서 암호화해서 올리므로 여기서는 읽을 수 없다.
-- 표는 아무도 직접 못 보고, 등록된 방 번호를 아는 앱만 trip_sync 함수로 읽고 쓴다.
create table if not exists public.trip_room (
  room text primary key,
  n bigint not null default 0
);
create table if not exists public.trip_item (
  room text not null references public.trip_room(room) on delete cascade,
  id text not null,
  d text not null,
  t bigint not null,
  n bigint not null,
  primary key (room, id)
);
create index if not exists trip_item_n on public.trip_item (room, n);
alter table public.trip_room enable row level security;
alter table public.trip_item enable row level security;
revoke all on public.trip_room, public.trip_item from public, anon, authenticated;

create or replace function public.trip_sync(p_room text, p_since bigint, p_rows jsonb)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare
  c bigint;
  x jsonb;
  res jsonb;
  cnt int;
  last bigint;
begin
  if jsonb_typeof(p_rows) <> 'array' or jsonb_array_length(p_rows) > 100 then
    raise exception 'bad rows';
  end if;
  -- 방을 잠가 여러 명이 동시에 올려도 순서 번호가 건너뛰지 않게 한다
  select r.n into c from public.trip_room r where r.room = p_room for update;
  if not found then
    raise exception 'no room';
  end if;
  for x in select e.value from jsonb_array_elements(p_rows) as e loop
    if length(x->>'id') is distinct from 43 or coalesce(length(x->>'d'), 0) not between 1 and 4000
       or (x->>'t')::bigint not between 1 and 99999999999999 then
      raise exception 'bad row';
    end if;
    c := c + 1;
    -- 같은 항목은 더 나중에 고친 것이 남는다
    insert into public.trip_item as i (room, id, d, t, n)
    values (p_room, x->>'id', x->>'d', (x->>'t')::bigint, c)
    on conflict (room, id) do update set d = excluded.d, t = excluded.t, n = excluded.n
    where excluded.t >= i.t;
  end loop;
  if jsonb_array_length(p_rows) > 0 then
    if (select count(*) from public.trip_item i where i.room = p_room) > 5000 then
      raise exception 'room full';
    end if;
    update public.trip_room set n = c where room = p_room;
  end if;
  select coalesce(jsonb_agg(jsonb_build_object('d', q.d, 'id', q.id, 't', q.t) order by q.n), '[]'::jsonb), count(*), max(q.n)
    into res, cnt, last
    from (select i.id, i.d, i.t, i.n from public.trip_item i
          where i.room = p_room and i.n > p_since order by i.n limit 300) q;
  return jsonb_build_object('rows', res, 'more', cnt = 300, 'n', case when cnt = 300 then last else c end);
end $$;
revoke all on function public.trip_sync(text, bigint, jsonb) from public;
grant execute on function public.trip_sync(text, bigint, jsonb) to anon;
