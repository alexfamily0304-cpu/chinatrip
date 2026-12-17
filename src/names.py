"""names.txt 를 앱에 넣을 names.json 으로 바꾼다. 글자마다 병음도 함께 넣는다.
사용법: pip install pypinyin 한 뒤 python src/names.py, 이어서 python src/build.py"""
import json, re
from collections import defaultdict
from pathlib import Path
from pypinyin import pinyin, Style

SRC = Path(__file__).resolve().parent
FIX = {'韩乐坊': 'hán lè fāng', '乐高': 'lè gāo', '好利来': 'hǎo lì lái', '家家悦': 'jiā jiā yuè', '重庆': 'chóng qìng',
       '音乐': 'yīn yuè', '银行': 'yín háng', '大厦': 'dà shà', '长城': 'cháng chéng', '着手机': 'zhe shǒu jī'}
rows = [x.split('|') for x in (SRC / 'names.txt').read_text(encoding='utf-8').splitlines() if x and x[0] != '#']
assert all(len(r) == 5 for r in rows)
one = lambda s: ' '.join(p[0] for p in pinyin(s, style=Style.TONE))
# 자주 쓰는 한자(GB2312 1급)와 앱에 나오는 한자
chars = {bytes([a, b]).decode('gb2312') for a in range(0xB0, 0xD8) for b in range(0xA1, 0xFF) if not (a == 0xD7 and b > 0xF9)}
texts = [p.read_text(encoding='utf-8') for p in [SRC / 'template.html', SRC / 'names.txt', *SRC.glob('*-planner.html')]]
runs = {m for t in texts for m in re.findall('[\u4e00-\u9fff]+', t)}
chars |= {c for r in runs for c in r}
by = defaultdict(str)
for c in sorted(chars):
    by[one(c)] += c
# 여러 소리로 읽는 글자가 든 이름은 통째로 적어 둔다
word = dict(FIX)
for r in sorted(runs):
    if 1 < len(r) < 13 and one(r) != ' '.join(one(c) for c in r) and not any(k in r for k in FIX):
        word[r] = one(r)
out = {'c': '|'.join(k + v for k, v in sorted(by.items())), 'w': word, 'n': ['|'.join(r) for r in rows]}
(SRC / 'names.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8', newline='\n')
print('이름', len(rows), '글자', len(chars), '낱말', len(word))
