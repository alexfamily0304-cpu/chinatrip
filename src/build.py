"""src/template.html 에 자료를 끼워 넣어 index.html 을 만든다.
사용법: python src/build.py"""
from pathlib import Path

SRC = Path(__file__).resolve().parent
read = lambda name: (SRC / name).read_text(encoding='utf-8')

def plan(name):
    t = read(name)
    return t[t.index('const P=['):t.index('let B={}')]

parts = {
    'WEIHAI': plan('weihai-planner.html'),
    'SHANGHAI': plan('shanghai-planner.html'),
    'PIC': read('pic.json'),   # 사진 출처
    'PM': read('pm.json'),     # 이름과 사진 짝
    'GEO': read('geo.json'),   # 동선 지도
    'NAMES': read('names.json'), # 이름 사전. src/names.py 로 만든다
}
html = read('template.html')
for key, value in parts.items():
    mark = f'/*{key}*/'
    assert html.count(mark) == 1, f'{mark} 표시가 하나여야 합니다'
    html = html.replace(mark, value)
(SRC.parent / 'index.html').write_text(html, encoding='utf-8', newline='\n')
print('index.html 완성', len(html))
