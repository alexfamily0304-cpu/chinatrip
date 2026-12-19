# 중국 여행 도우미

중국 자유여행 계획을 돕는 한 페이지 웹앱입니다. 서버 없이 `index.html`만 열면 됩니다.

바로 열기: https://alexfamily0304-cpu.github.io/chinatrip/

## 파일

| 파일 | 내용 |
|---|---|
| `index.html` | 완성된 앱. 직접 고치지 않고 아래 명령으로 만듭니다 |
| `img/` | 앱에 나오는 사진 |
| `src/template.html` | 화면과 동작. 앱을 고칠 때 여는 파일 |
| `src/*-planner.html` | 웨이하이, 상하이 볼거리 자료 |
| `src/pic.json`, `src/pm.json` | 사진 출처, 이름과 사진 짝 |
| `src/geo.json` | 동선 지도 자료 |
| `src/sync.sql`, `src/sync.py` | 동료끼리 일정, 준비물, 경비를 맞추는 저장소(Supabase) 만들기 |
| `src/build.py` | 위 자료를 합쳐 `index.html`을 만듭니다 |
| `manifest.webmanifest`, `sw.js`, `icon-*.png` | 휴대폰 홈 화면에 설치하고 인터넷 없이 여는 데 쓰는 파일. 아이콘은 `src/icons.py`로 그립니다 |

## 고치기

```
python src/build.py
```

## 여행 동료와 일정 나누기

```
python src/share.py
```

개인 일정을 암호화해 `trip.enc`로 만듭니다. 코드가 든 공유 링크(`앱 주소#8글자코드`)로 연 사람에게만 일정이 보입니다.
`my-trip.html`, `share-code.txt`, `share-key.txt`는 올리지 않습니다.

## 알아둘 점

- 일정, 쇼핑리스트, 준비물, 경비, 예약 정보는 보고 있는 브라우저에 저장됩니다. 공유 링크로 연 여행의 일정, 준비물, 경비는 암호화해서 동료끼리 맞춥니다.
- `trip.enc`를 새로 올리면 동료끼리 고친 일정 대신 새 원본이 열립니다. 고친 일정은 각자 휴대폰에 '내가 고친 일정'으로 남습니다.
- AI 기능(일정 만들기, 사진으로 찾기, 캡처 읽고 정리하기, 최신 예보 찾기)은 claude.ai 안에서 열었을 때만 동작합니다. 웹페이지에서는 캡처와 이름, 메모를 직접 넣어 모읍니다.
- 캡처로 모은 곳은 작게 줄인 사진과 메모를 함께 그 브라우저에만 저장합니다. 동료에게는 보내지 않습니다.
- 사진은 위키미디어 공용, 플리커, Open Food Facts의 공개 사진입니다. 사진마다 라이선스가 다르며 앱의 '사진 출처'에 적혀 있습니다.
- 지도 자료는 © OpenStreetMap 기여자, 날씨 기록과 예보는 Open-Meteo(CC BY 4.0, 예보는 앱이 도시 좌표로 직접 받음), 환율은 [ExchangeRate-API](https://www.exchangerate-api.com)입니다.

## 이름 사전

한국어나 영어로 조금 틀리게 적어도 중국어 이름을 찾아주는 사전은 `src/names.txt`에 있습니다. 고친 뒤에는 `pip install pypinyin`을 한 번 하고 `python src/names.py`, `python src/build.py` 순서로 실행합니다.
