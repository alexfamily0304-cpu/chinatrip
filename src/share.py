"""개인 일정(my-trip.html)을 암호화해 trip.enc 로 만든다. 올려도 되는 파일은 trip.enc 뿐이다.
공유 링크의 # 뒤에는 share-code.txt 의 8글자 코드가 붙는다. 코드로 진짜 열쇠(share-key.txt)를 푼다.
share-code.txt 와 share-key.txt 는 올리지 않는다.
사용법: python src/share.py"""
import base64, hashlib, json, os, secrets, shutil, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
b64 = lambda b: base64.urlsafe_b64encode(b).decode().rstrip('=')
page = (ROOT / 'my-trip.html').read_text(encoding='utf-8')
trip = json.JSONDecoder().raw_decode(page[page.index('const D=') + 8:])[0]['trip']
codefile = ROOT / 'share-code.txt'
if not codefile.exists():
    codefile.write_text(''.join(secrets.choice('abcdefghjkmnpqrstuvwxyz23456789') for _ in range(8)), encoding='ascii')
code = codefile.read_text(encoding='ascii').strip()
trip['_c'] = code  # 앱의 공유하기 버튼이 쓴다
text = json.dumps(trip, ensure_ascii=False, separators=(',', ':')).encode()

keyfile = ROOT / 'share-key.txt'
if not keyfile.exists():
    keyfile.write_text(b64(os.urandom(16)), encoding='ascii')
key64 = keyfile.read_text(encoding='ascii').strip()
key = base64.urlsafe_b64decode(key64 + '==')
# Git 에 들어 있는 OpenSSL 로 암호화한다 (AES-128-CBC)
ssl = shutil.which('openssl') or r'C:\Program Files\Git\usr\bin\openssl.exe'
def lock(k, data):
    iv = os.urandom(16)
    enc = subprocess.run([ssl, 'enc', '-aes-128-cbc', '-K', k.hex(), '-iv', iv.hex()], input=data, capture_output=True, check=True).stdout
    return {'iv': b64(iv), 'd': b64(enc)}

# 코드가 짧으므로 하나씩 넣어 보는 공격이 느려지게 60만 번 계산해서 쓴다
salt = os.urandom(16)
slow = hashlib.pbkdf2_hmac('sha256', code.encode(), salt, 600000, 16)
# v 는 일정이 바뀌었는지 보는 번호. 열쇠를 섞어 내용을 짐작할 수 없게 한다
v = hashlib.sha256(key + text).hexdigest()[:12]
out = {'v': v, **lock(key, text), 'w': {'salt': b64(salt), **lock(slow, key)}}
(ROOT / 'trip.enc').write_text(json.dumps(out), encoding='ascii', newline='\n')
print('trip.enc 완성. 공유 링크 끝에 붙일 것: #' + code)
