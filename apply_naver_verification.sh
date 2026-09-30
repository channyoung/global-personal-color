#!/usr/bin/env bash
set -e

# ==============================================================
# Find Your Personal Color -- 네이버 서치어드바이저 소유확인 태그 전체 페이지 배포
# 모든 *.html 파일의 <head> 바로 다음 줄에 naver-site-verification 삽입
# (이미 있으면 건너뜀 -> 여러 번 실행해도 안전)
# Run this from the ROOT of your cloned repo (global-personal-color/)
# ==============================================================

echo "네이버 소유확인 태그 전체 페이지 삽입 중..."
python3 - <<'PYEOF_PATCH'
import glob

SNIPPET = '    <meta name="naver-site-verification" content="a123448fbb7668e2f9cef20a6eb6c0c0091c662a" />'

added, skipped_has_tag, skipped_no_head = 0, 0, 0

for path in sorted(glob.glob('**/*.html', recursive=True)):
    with open(path, encoding='utf-8') as f:
        content = f.read()

    if 'naver-site-verification' in content:
        skipped_has_tag += 1
        continue

    if '<head>' not in content:
        print(f'  [건너뜀 - head 없음] {path}')
        skipped_no_head += 1
        continue

    content = content.replace('<head>', '<head>\n' + SNIPPET, 1)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    added += 1

print(f'추가됨: {added}개 / 이미 있어서 건너뜀: {skipped_has_tag}개 / head 없어서 건너뜀: {skipped_no_head}개')
PYEOF_PATCH

echo "커밋 및 푸시..."
git add -A
git commit -m "Add Naver Search Advisor site verification tag to all pages"
git push

echo "완료. Vercel 재배포(1~2분) 후 네이버 서치어드바이저로 돌아가서 '소유확인' 버튼을 누르시면 됩니다."
