"""개인 일정(my-trip.html)을 암호화해 trip.enc 로 만든다. 올려도 되는 파일은 trip.enc 뿐이다.
열쇠는 share-key.txt 에만 있고 공유 링크의 # 뒤에 붙는다. share-key.txt 는 올리지 않는다.
사용법: python src/share.py"""
import base64, hashlib, json, os, shutil, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
b64 = lambda b: base64.urlsafe_b64encode(b).decode().rstrip('=')
page = (ROOT / 'my-trip.html').read_text(encoding='utf-8')
trip = json.JSONDecoder().raw_decode(page[page.index('const D=') + 8:])[0]['trip']
text = json.dumps(trip, ensure_ascii=False, separators=(',', ':')).encode()

keyfile = ROOT / 'share-key.txt'
if not keyfile.exists():
    keyfile.write_text(b64(os.urandom(16)), encoding='ascii')
key64 = keyfile.read_text(encoding='ascii').strip()
key = base64.urlsafe_b64decode(key64 + '==')
iv = os.urandom(16)
# Git 에 들어 있는 OpenSSL 로 암호화한다 (AES-128-CBC)
ssl = shutil.which('openssl') or r'C:\Program Files\Git\usr\bin\openssl.exe'
enc = subprocess.run([ssl, 'enc', '-aes-128-cbc', '-K', key.hex(), '-iv', iv.hex()], input=text, capture_output=True, check=True).stdout
# v 는 일정이 바뀌었는지 보는 번호. 열쇠를 섞어 내용을 짐작할 수 없게 한다
v = hashlib.sha256(key + text).hexdigest()[:12]
out = {'v': v, 'iv': b64(iv), 'd': b64(enc)}
(ROOT / 'trip.enc').write_text(json.dumps(out), encoding='ascii', newline='\n')
print('trip.enc 완성. 공유 링크 끝에 붙일 것: #k=' + key64)
