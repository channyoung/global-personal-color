#!/usr/bin/env bash
set -e

# ==============================================================
# Find Your Personal Color -- AdSense 연결 코드 전체 페이지 배포
# 모든 *.html 파일의 <head> 바로 다음 줄에 AdSense 스크립트 삽입
# (이미 코드가 있으면 건너뜀 -> 여러 번 실행해도 안전)
# Run this from the ROOT of your cloned repo (global-personal-color/)
# ==============================================================

echo "AdSense 코드 전체 페이지 삽입 중..."
python3 - <<'PYEOF_PATCH'
import glob

SNIPPET = '''    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7132160140100058"
     crossorigin="anonymous"></script>'''

added, skipped_has_code, skipped_no_head = 0, 0, 0

for path in sorted(glob.glob('**/*.html', recursive=True)):
    with open(path, encoding='utf-8') as f:
        content = f.read()

    if 'googlesyndication.com' in content:
        skipped_has_code += 1
        continue

    if '<head>' not in content:
        print(f'  [건너뜀 - head 없음] {path}')
        skipped_no_head += 1
        continue

    content = content.replace('<head>', '<head>\n' + SNIPPET, 1)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    added += 1

print(f'추가됨: {added}개 / 이미 있어서 건너뜀: {skipped_has_code}개 / head 없어서 건너뜀: {skipped_no_head}개')
PYEOF_PATCH

echo "커밋 및 푸시..."
git add -A
git commit -m "Add AdSense connection code to all pages for site verification"
git push

echo "완료. AdSense 심사 페이지로 돌아가서 'I've placed the code' 체크박스를 누르고 제출하시면 됩니다."
