"""Supabase 에 붙여넣을 my-supabase.sql 을 만든다. 방 번호가 들어 있으니 올리지 않는다.
사용법: python src/sync.py"""
import base64, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
key = (ROOT / 'share-key.txt').read_text(encoding='ascii').strip()
room = base64.urlsafe_b64encode(hashlib.sha256(('room:' + key).encode()).digest()).decode().rstrip('=')
sql = (ROOT / 'src/sync.sql').read_text(encoding='utf-8')
(ROOT / 'my-supabase.sql').write_text(sql + f"\ninsert into public.trip_room (room) values ('{room}') on conflict do nothing;\n", encoding='utf-8', newline='\n')
print('my-supabase.sql 완성')
