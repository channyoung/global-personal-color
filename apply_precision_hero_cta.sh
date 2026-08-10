#!/usr/bin/env bash
set -e

# ==============================================================
# Find Your Personal Color -- 정밀 진단 버튼을 히어로(상단)로 노출
# ko/index.html의 "무료로 진단 시작하기" 버튼 옆에
# "정밀 진단(12타입)" 버튼을 나란히 추가합니다.
# (ko/precision/ 페이지, 결과화면 CTA, footer 링크, sitemap은
#  이미 이전 apply_precision_ko.sh로 배포 완료된 상태를 전제로 함)
# Run this from the ROOT of your cloned repo (global-personal-color/)
# ==============================================================

echo "1/2 ko/index.html 히어로 영역 패치..."
python3 - <<'PYEOF_PATCH'
path = 'ko/index.html'
with open(path, encoding='utf-8') as f:
    content = f.read()

# --- CSS: btn-outline 스타일 추가 ---
anchor_css = """        .btn-primary{font-family:'Inter',sans-serif;font-weight:600;font-size:0.95rem;background:var(--ink);color:var(--canvas);border:none;padding:15px 28px;border-radius:10px;cursor:pointer;letter-spacing:-0.01em;transition:transform .15s ease, background .15s ease;}
        .btn-primary:hover{background:var(--brand);transform:translateY(-1px);}
        .cta-note{font-size:0.8rem;color:var(--ink-faint);}"""
replacement_css = """        .btn-primary{font-family:'Inter',sans-serif;font-weight:600;font-size:0.95rem;background:var(--ink);color:var(--canvas);border:none;padding:15px 28px;border-radius:10px;cursor:pointer;letter-spacing:-0.01em;transition:transform .15s ease, background .15s ease;}
        .btn-primary:hover{background:var(--brand);transform:translateY(-1px);}
        .btn-outline{display:inline-block;font-family:'Inter',sans-serif;font-weight:600;font-size:0.95rem;background:transparent;color:var(--ink);border:1.5px solid var(--border-strong);padding:13.5px 26px;border-radius:10px;cursor:pointer;text-decoration:none;letter-spacing:-0.01em;transition:all .15s ease;}
        .btn-outline:hover{border-color:var(--brand);color:var(--brand);background:var(--brand-soft);transform:translateY(-1px);}
        .cta-note{font-size:0.8rem;color:var(--ink-faint);width:100%;}
        @media (max-width:860px){.cta-note{width:auto;}}"""

if anchor_css not in content:
    raise SystemExit('[patch 실패] btn-primary/cta-note CSS 앵커를 찾지 못했습니다. ko/index.html이 이미 다르게 변경되었을 수 있어요. 수동으로 확인해주세요.')
content = content.replace(anchor_css, replacement_css, 1)

# --- 히어로 cta-row에 정밀 진단 버튼 추가 ---
anchor_html = """            <div class="cta-row">
                <button class="btn-primary" onclick="startQuiz();document.getElementById('quiz-container').scrollIntoView({behavior:'smooth'});">무료로 진단 시작하기</button>
                <span class="cta-note">4문항 · 소요시간 1분</span>
            </div>"""
replacement_html = """            <div class="cta-row">
                <button class="btn-primary" onclick="startQuiz();document.getElementById('quiz-container').scrollIntoView({behavior:'smooth'});">무료로 진단 시작하기</button>
                <a href="/ko/precision/" class="btn-outline">🔬 정밀 진단 (12타입)</a>
                <span class="cta-note">무료 진단 4문항 · 1분&nbsp;&nbsp;|&nbsp;&nbsp;정밀 진단 17문항 · 3분</span>
            </div>"""

if anchor_html not in content:
    raise SystemExit('[patch 실패] 히어로 cta-row 앵커를 찾지 못했습니다. ko/index.html이 이미 다르게 변경되었을 수 있어요. 수동으로 확인해주세요.')
content = content.replace(anchor_html, replacement_html, 1)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print('  -> ko/index.html 히어로 패치 완료')
PYEOF_PATCH

echo "2/2 커밋 및 푸시..."
git add -A
git commit -m "Surface precision (12-type) diagnosis link in hero CTA row, next to free diagnosis button"
git push

echo "완료. Vercel이 GitHub 연동을 통해 자동으로 재배포합니다."
echo "배포 확인: https://findyourpersonalcolor.com/ko/"
