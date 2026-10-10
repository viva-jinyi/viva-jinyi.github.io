"""viva-jinyi.github.io — 예전 POOPIEMATE 주소를 계속 살려 두는 곳.

App 2.0.0 이하와 스토어 등록 정보가 아래 주소를 연다. GitHub Pages 주소는 저장소를 가진 계정에 묶여 있어서,
저장소들을 poopiemate 조직으로 옮긴 뒤에도 이 계정의 사이트(viva-jinyi.github.io)가 같은 길을 맡는다.

- /poopiemate-legal/privacy-ko …  정책 페이지 — poopiemate.com 빌드 결과를 그대로 복사 (내용·디자인 같음, canonical은 poopiemate.com)
- /poopiemate-website/…           예전 홈페이지 주소 — poopiemate.com 같은 길로 넘긴다 (404.html)

python3 src/build.py    (../poopiemate-website 를 먼저 빌드)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = Path.home() / 'project/poopiemate-website'
SITE = 'https://poopiemate.com'
PAGES = {
    'index': '/privacy/', 'privacy-ko': '/privacy/', 'privacy-en': '/en/privacy/',
    'terms-ko': '/terms/', 'terms-en': '/en/terms/',
    'support-ko': '/support/', 'support-en': '/en/support/',
    'licenses-ko': '/licenses/', 'licenses-en': '/en/licenses/',
}

out = ROOT / 'poopiemate-legal'
out.mkdir(exist_ok=True)
for name, path in PAGES.items():
    html = (WEB / path.strip('/') / 'index.html').read_text(encoding='utf-8')
    # 사이트 안 경로를 poopiemate.com 절대 주소로 (//로 시작하는 외부 주소는 그대로)
    html = re.sub(r'(\s(?:src|href|poster|content)=")/(?!/)', rf'\1{SITE}/', html)
    html = re.sub(r'(srcset="[^"]*)', lambda m: re.sub(r'(^srcset="|,\s*)/(?!/)', rf'\1{SITE}/', m.group(1)), html)
    (out / f'{name}.html').write_text(html, encoding='utf-8')
    print('poopiemate-legal/' + name, '←', SITE + path)
