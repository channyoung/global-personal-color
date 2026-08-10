#!/usr/bin/env bash
set -e

# ==============================================================
# Find Your Personal Color -- 매칭 가이드(헤어/립/의상) 신규 추가 + 연결
# 1) ko/guide/clothing-color-guide.html 신규 작성
# 2) hair/lipstick 가이드 상호 크로스링크에 의상 가이드 추가
# 3) ko/guide/index.html 상단에 '카테고리별 스타일링 가이드' 3장 노출
# 4) ko/index.html, ko/precision/index.html 결과화면에 헤어/립/의상 링크 추가
# 5) sitemap.xml에 신규 아티클 URL 추가
# Run this from the ROOT of your cloned repo (global-personal-color/)
# ==============================================================

echo "1/5 ko/guide/clothing-color-guide.html 신규 작성..."
mkdir -p ko/guide
cat > ko/guide/clothing-color-guide.html <<'EOF_GPC'
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>퍼스널 컬러별 옷 색상 코디 가이드 | Find Your Personal Color</title>
    <meta name="description" content="계절 타입별로 어울리는 옷 색상부터, 쇼핑할 때 실패하지 않는 실전 체크리스트까지 정리했습니다.">
    <link rel="canonical" href="https://findyourpersonalcolor.com/ko/guide/clothing-color-guide.html">
    <meta name="robots" content="index, follow">
    <meta property="og:type" content="article">
    <meta property="og:title" content="퍼스널 컬러별 옷 색상 코디 가이드">
    <meta property="og:description" content="계절 타입별로 어울리는 옷 색상부터, 쇼핑할 때 실패하지 않는 실전 체크리스트까지 정리했습니다.">
    <meta property="og:url" content="https://findyourpersonalcolor.com/ko/guide/clothing-color-guide.html">
    <meta property="og:image" content="https://findyourpersonalcolor.com/images/og-image.png">
    <meta property="og:locale" content="ko_KR">
    <script type="application/ld+json">
    {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": "퍼스널 컬러별 옷 색상 코디 가이드",
        "description": "계절 타입별로 어울리는 옷 색상부터, 쇼핑할 때 실패하지 않는 실전 체크리스트까지 정리했습니다.",
        "author": { "@type": "Organization", "name": "Find Your Personal Color" },
        "publisher": { "@type": "Organization", "name": "Find Your Personal Color" },
        "mainEntityOfPage": "https://findyourpersonalcolor.com/ko/guide/clothing-color-guide.html",
        "inLanguage": "ko"
    }
    </script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="guide.css">
    <!-- Google tag (gtag.js) with Consent Mode v2 -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-MRBJH5C8SZ"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){dataLayer.push(arguments);}
      gtag('consent', 'default', {
        'ad_storage': 'denied',
        'ad_user_data': 'denied',
        'ad_personalization': 'denied',
        'analytics_storage': 'denied',
        'wait_for_update': 500
      });
      gtag('js', new Date());
      gtag('config', 'G-MRBJH5C8SZ');
    </script>
</head>
<body>
    <header class="wrap">
        <div class="nav">
            <a href="/ko/" class="logo">Find Your Personal Color</a>
            <div class="lang-tabs">
                <a href="/ko/" class="active">KO</a>
                <a href="/en/">EN</a>
                <a href="/ja/">JA</a>
                <a href="/es/">ES</a>
                <a href="/zh/">ZH</a>
                <a href="/de/">DE</a>
                <a href="/pt/">PT</a>
            </div>
        </div>
    </header>
    <div class="wrap crumb"><a href="/ko/">홈</a> / <a href="/ko/guide/">가이드</a> / 퍼스널 컬러별 옷 색상 코디 가이드</div>

    <div class="wrap article-header">
        <span class="tag tag-styling">스타일링 팁</span>
        <h1 class="serif">퍼스널 컬러별 옷 색상 코디 가이드</h1>
        <div class="article-meta">읽는 시간 6분 &middot; Find Your Personal Color</div>
    </div>

    <div class="wrap article-body">
        <p class="lead">옷은 얼굴 주변에서 가장 넓은 면적을 차지하는 색입니다. 톤과 맞지 않는 색을 입으면 안색이 칙칙해 보이거나 피곤해 보일 수 있지만, 맞는 색을 입으면 같은 얼굴도 훨씬 생기 있고 화사해 보입니다.</p>
        <h2>옷 색깔이 인상에 미치는 영향</h2>
        <p>얼굴과 가까운 상의일수록 피부에 반사되는 빛의 영향이 커집니다. 언더톤과 반대되는 색을 상의로 입으면 피부가 뜨거나 어두워 보일 수 있고, 반대로 톤이 맞는 색은 피부를 화사하게 보정해주는 효과가 있습니다. 하의나 신발처럼 얼굴에서 먼 부위는 상대적으로 영향이 적기 때문에, 톤에 자신이 없다면 상의부터 맞춰보는 것이 가장 효과가 큽니다.</p>
        <h2>계절별 추천 의상 컬러</h2>
        <ul>
            <li><strong>봄 웜톤</strong>: 코랄, 피치, 아이보리, 밝은 카멜</li>
            <li><strong>여름 쿨톤</strong>: 라벤더, 스카이 블루, 그레이시 핑크, 소프트 네이비</li>
            <li><strong>가을 웜톤</strong>: 카키, 머스터드, 브릭 레드, 초콜릿 브라운</li>
            <li><strong>겨울 쿨톤</strong>: 퓨어 화이트, 블랙, 로열 블루, 버건디</li>
        </ul>
        <h2>쇼핑할 때 실패하지 않는 법</h2>
        <p>매장 조명은 실제 자연광과 다르게 보이는 경우가 많으므로, 가능하면 매장 입구나 창가 근처의 자연광에서 옷을 얼굴 옆에 대보고 확인하는 것이 좋습니다. 흰색이나 베이지 같은 기본 아이템부터 내 톤에 맞는 색으로 채워두면, 다른 옷들과 조합했을 때 활용도가 훨씬 높아집니다.</p>
        <h2>톤과 안 맞는 색을 입고 싶을 때</h2>
        <p>좋아하는 색이 내 퍼스널 컬러와 안 맞더라도 포기할 필요는 없습니다. 얼굴에서 먼 하의, 신발, 가방 같은 아이템에 배치하거나, 얼굴 쪽에는 스카프나 액세서리로 톤에 맞는 색을 더해 균형을 맞추는 방법이 있습니다. 이렇게 하면 좋아하는 컬러도 포기하지 않으면서 얼굴 톤도 함께 살릴 수 있습니다.</p>
    </div>

    <div class="wrap">
    <div class="cta-card">
        <h3>내 퍼스널 컬러가 궁금하다면?</h3>
        <p>4가지 질문과 AI 사진 분석으로 1분 만에 무료로 진단해보세요.</p>
        <a href="/ko/#quiz-container" class="btn">지금 진단하기</a>
    </div>
    </div>

    <div class="related">
        <h3 class="serif">함께 보면 좋은 글</h3>
        <div class="article-grid related-grid">
            <a class="article-card" href="hair-color-guide.html">
                <span class="tag tag-styling">스타일링 팁</span>
                <h3>퍼스널 컬러별 헤어 컬러 추천</h3>
                <p>계절 타입별로 어울리는 헤어 컬러와, 염색 전에 꼭 확인해야 할 것들을 정리했습니다.</p>
            </a>
            <a class="article-card" href="lipstick-color-guide.html">
                <span class="tag tag-styling">스타일링 팁</span>
                <h3>퍼스널 컬러에 맞는 립스틱 고르는 법</h3>
                <p>계절별로 어울리는 립 컬러부터, 매장에서 실패 없이 립스틱을 고르는 실전 테스트 방법까지 소개합니다.</p>
            </a>
            <a class="article-card" href="interview-wedding-styling.html">
                <span class="tag tag-styling">스타일링 팁</span>
                <h3>면접·결혼식처럼 중요한 날, 완벽한 룩 만들기</h3>
                <p>면접룩부터 하객룩까지, 중요한 자리에서 퍼스널 컬러를 활용해 좋은 인상을 남기는 방법을 소개합니다.</p>
            </a>
        </div>
    </div>

    <footer class="wrap">
        <div class="flinks">
            <a href="/ko/about.html">서비스 소개</a>
            <a href="/ko/privacy.html">개인정보처리방침</a>
            <a href="/ko/terms.html">이용약관</a>
            <a href="/ko/contact.html">문의하기</a>
        </div>
        <div class="fcopy">&copy; 2026 Find Your Personal Color. All rights reserved.</div>
    </footer>
    <div id="consent-banner" class="consent-banner">
        <div class="consent-banner-inner">
            <p>이 사이트는 더 나은 경험을 위해 쿠키를 사용합니다. <a href="/ko/privacy.html">자세히 보기</a></p>
            <div class="consent-banner-btns">
                <button id="consent-reject" class="consent-btn consent-btn-secondary">거부</button>
                <button id="consent-accept" class="consent-btn consent-btn-primary">동의</button>
            </div>
        </div>
    </div>
    <style>
        .consent-banner{position:fixed;left:0;right:0;bottom:0;z-index:9999;background:var(--card,#FBF9F4);border-top:1px solid var(--border,rgba(43,36,32,0.12));padding:16px 20px;display:none;box-shadow:0 -4px 20px rgba(0,0,0,0.08);}
        .consent-banner.show{display:block;}
        .consent-banner-inner{max-width:900px;margin:0 auto;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;}
        .consent-banner p{margin:0;font-size:0.85rem;color:var(--ink-soft,#6E6156);flex:1;min-width:220px;}
        .consent-banner a{color:var(--brand,#6B3F4D);text-decoration:underline;}
        .consent-banner-btns{display:flex;gap:10px;flex-shrink:0;}
        .consent-btn{padding:9px 18px;border-radius:8px;font-size:0.82rem;font-weight:600;cursor:pointer;border:none;font-family:inherit;}
        .consent-btn-primary{background:var(--ink,#2B2420);color:var(--canvas,#F3EFE6);}
        .consent-btn-secondary{background:transparent;color:var(--ink-soft,#6E6156);border:1px solid var(--border-strong,rgba(43,36,32,0.22));}
    </style>
    <script>
    (function(){
        var KEY = 'cookie_consent';
        var saved = localStorage.getItem(KEY);
        function updateConsent(granted){
            gtag('consent', 'update', {
                'ad_storage': granted ? 'granted' : 'denied',
                'ad_user_data': granted ? 'granted' : 'denied',
                'ad_personalization': granted ? 'granted' : 'denied',
                'analytics_storage': granted ? 'granted' : 'denied'
            });
        }
        if (saved === 'granted') { updateConsent(true); }
        else if (saved === 'denied') { updateConsent(false); }
        else {
            var b = document.getElementById('consent-banner');
            if (b) b.classList.add('show');
        }
        var acceptBtn = document.getElementById('consent-accept');
        var rejectBtn = document.getElementById('consent-reject');
        if (acceptBtn) acceptBtn.addEventListener('click', function(){
            localStorage.setItem(KEY, 'granted');
            updateConsent(true);
            document.getElementById('consent-banner').classList.remove('show');
        });
        if (rejectBtn) rejectBtn.addEventListener('click', function(){
            localStorage.setItem(KEY, 'denied');
            updateConsent(false);
            document.getElementById('consent-banner').classList.remove('show');
        });
    })();
    </script>
</body>
</html>
EOF_GPC

echo "2/5 hair-color-guide.html / lipstick-color-guide.html 크로스링크 패치..."
python3 - <<'PYEOF_PATCH'
path = 'ko/guide/hair-color-guide.html'
with open(path, encoding='utf-8') as f:
    content = f.read()
anchor = '''            <a class="article-card" href="winter-cool-guide.html">
                <span class="tag tag-winter">겨울 쿨톤</span>
                <h3>겨울 쿨톤 완벽 가이드 — 어울리는 컬러, 메이크업, 옷 스타일링</h3>
                <p>겨울 쿨톤의 특징부터 어울리는 컬러 팔레트, 메이크업, 옷과 액세서리 스타일링 팁까지 한 번에 정리했습니다.</p>
            </a>'''
replacement = '''            <a class="article-card" href="clothing-color-guide.html">
                <span class="tag tag-styling">스타일링 팁</span>
                <h3>퍼스널 컬러별 옷 색상 코디 가이드</h3>
                <p>계절 타입별로 어울리는 옷 색상부터, 쇼핑할 때 실패하지 않는 실전 체크리스트까지 정리했습니다.</p>
            </a>'''
if anchor in content:
    content = content.replace(anchor, replacement, 1)
    print('  -> hair-color-guide.html 패치 완료')
else:
    print('  [건너뜀] hair-color-guide.html 앵커를 찾지 못했습니다. 수동으로 확인해주세요.')
with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

path = 'ko/guide/lipstick-color-guide.html'
with open(path, encoding='utf-8') as f:
    content = f.read()
anchor = '''            <a class="article-card" href="spring-warm-guide.html">
                <span class="tag tag-spring">봄 웜톤</span>
                <h3>봄 웜톤 완벽 가이드 — 어울리는 컬러, 메이크업, 옷 스타일링</h3>
                <p>봄 웜톤의 특징부터 어울리는 컬러 팔레트, 메이크업, 옷과 액세서리 스타일링 팁까지 한 번에 정리했습니다.</p>
            </a>'''
replacement = '''            <a class="article-card" href="clothing-color-guide.html">
                <span class="tag tag-styling">스타일링 팁</span>
                <h3>퍼스널 컬러별 옷 색상 코디 가이드</h3>
                <p>계절 타입별로 어울리는 옷 색상부터, 쇼핑할 때 실패하지 않는 실전 체크리스트까지 정리했습니다.</p>
            </a>'''
if anchor in content:
    content = content.replace(anchor, replacement, 1)
    print('  -> lipstick-color-guide.html 패치 완료')
else:
    print('  [건너뜀] lipstick-color-guide.html 앵커를 찾지 못했습니다. 수동으로 확인해주세요.')
with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
PYEOF_PATCH

echo "3/5 ko/guide/index.html 패치 (카테고리별 가이드 강조 섹션 추가)..."
python3 - <<'PYEOF_PATCH2'
path = 'ko/guide/index.html'
with open(path, encoding='utf-8') as f:
    content = f.read()

anchor = '''    <div class="wrap guide-hero">
        <h1 class="serif">퍼스널 컬러 가이드</h1>
        <p>기초 이론부터 계절별 완벽 가이드, 메이크업과 스타일링 팁까지 — 전문적인 퍼스널 컬러 아티클을 만나보세요.</p>
    </div>
    <div class="wrap article-grid">
            <a class="article-card" href="what-is-personal-color.html">
                <span class="tag tag-basic">기초 가이드</span>
                <h3>퍼스널 컬러란 무엇인가 — 초보자를 위한 완벽 가이드</h3>
                <p>퍼스널 컬러의 기본 개념부터 4계절 분류 원리, 정확한 진단 방법까지 처음 접하는 분들을 위해 쉽게 정리했습니다.</p>'''

replacement = '''    <div class="wrap guide-hero">
        <h1 class="serif">퍼스널 컬러 가이드</h1>
        <p>기초 이론부터 계절별 완벽 가이드, 메이크업과 스타일링 팁까지 — 전문적인 퍼스널 컬러 아티클을 만나보세요.</p>
    </div>

    <div class="wrap" style="margin-bottom:6px;">
        <h2 class="serif" style="font-size:1.3rem;margin:0 0 4px;">카테고리별 스타일링 가이드</h2>
        <p style="color:var(--ink-soft);font-size:0.9rem;margin:0;">내 톤에 맞는 헤어·립·의상 컬러를 바로 확인해보세요</p>
    </div>
    <div class="wrap article-grid" style="padding-bottom:36px;">
        <a class="article-card" href="hair-color-guide.html">
            <span class="tag tag-styling">스타일링 팁</span>
            <h3>퍼스널 컬러별 헤어 컬러 추천</h3>
            <p>계절 타입별로 어울리는 헤어 컬러와, 염색 전에 꼭 확인해야 할 것들을 정리했습니다.</p>
            <div class="meta">읽는 시간 5분</div>
        </a>
        <a class="article-card" href="lipstick-color-guide.html">
            <span class="tag tag-styling">스타일링 팁</span>
            <h3>퍼스널 컬러에 맞는 립스틱 고르는 법</h3>
            <p>계절별로 어울리는 립 컬러부터, 매장에서 실패 없이 립스틱을 고르는 실전 테스트 방법까지 소개합니다.</p>
            <div class="meta">읽는 시간 5분</div>
        </a>
        <a class="article-card" href="clothing-color-guide.html">
            <span class="tag tag-styling">스타일링 팁</span>
            <h3>퍼스널 컬러별 옷 색상 코디 가이드</h3>
            <p>계절 타입별로 어울리는 옷 색상부터, 쇼핑할 때 실패하지 않는 실전 체크리스트까지 정리했습니다.</p>
            <div class="meta">읽는 시간 6분</div>
        </a>
    </div>

    <div class="wrap" style="margin-bottom:6px;">
        <h2 class="serif" style="font-size:1.3rem;margin:0;">전체 아티클</h2>
    </div>
    <div class="wrap article-grid">
            <a class="article-card" href="what-is-personal-color.html">
                <span class="tag tag-basic">기초 가이드</span>
                <h3>퍼스널 컬러란 무엇인가 — 초보자를 위한 완벽 가이드</h3>
                <p>퍼스널 컬러의 기본 개념부터 4계절 분류 원리, 정확한 진단 방법까지 처음 접하는 분들을 위해 쉽게 정리했습니다.</p>'''

if anchor in content:
    content = content.replace(anchor, replacement, 1)
    print('  -> 카테고리별 가이드 섹션 삽입 완료')
else:
    raise SystemExit('[patch 실패] guide/index.html 상단 앵커를 찾지 못했습니다. 수동으로 확인해주세요.')

anchor2 = '''            <a class="article-card" href="hair-color-guide.html">
                <span class="tag tag-styling">스타일링 팁</span>
                <h3>퍼스널 컬러별 헤어 컬러 추천</h3>
                <p>계절 타입별로 어울리는 헤어 컬러와, 염색 전에 꼭 확인해야 할 것들을 정리했습니다.</p>
                <div class="meta">읽는 시간 5분</div>
            </a>'''
replacement2 = '''            <a class="article-card" href="hair-color-guide.html">
                <span class="tag tag-styling">스타일링 팁</span>
                <h3>퍼스널 컬러별 헤어 컬러 추천</h3>
                <p>계절 타입별로 어울리는 헤어 컬러와, 염색 전에 꼭 확인해야 할 것들을 정리했습니다.</p>
                <div class="meta">읽는 시간 5분</div>
            </a>
            <a class="article-card" href="clothing-color-guide.html">
                <span class="tag tag-styling">스타일링 팁</span>
                <h3>퍼스널 컬러별 옷 색상 코디 가이드</h3>
                <p>계절 타입별로 어울리는 옷 색상부터, 쇼핑할 때 실패하지 않는 실전 체크리스트까지 정리했습니다.</p>
                <div class="meta">읽는 시간 6분</div>
            </a>'''

count = content.count(anchor2)
if count == 1:
    content = content.replace(anchor2, replacement2, 1)
    print('  -> 전체 아티클 목록에 의상 가이드 추가 완료')
else:
    print(f'  [건너뜀] 전체 아티클 목록 앵커가 {count}번 발견되었습니다 (1번이어야 함). 수동으로 확인해주세요.')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
PYEOF_PATCH2

echo "4/5 ko/index.html, ko/precision/index.html 결과화면에 매칭 가이드 링크 추가..."
python3 - <<'PYEOF_PATCH3'
path = 'ko/index.html'
with open(path, encoding='utf-8') as f:
    content = f.read()

anchor_css = '''        #best-color-title,#match-guide-title{font-family:'Fraunces',serif;font-weight:500;font-size:1.02rem;text-align:center;margin:22px 0 12px;color:var(--ink);}'''
replacement_css = '''        #best-color-title,#match-guide-title{font-family:'Fraunces',serif;font-weight:500;font-size:1.02rem;text-align:center;margin:22px 0 12px;color:var(--ink);}
        .match-guide-links{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-bottom:18px;}
        .match-guide-links a{font-size:0.82rem;font-weight:600;color:var(--ink);background:var(--card);border:1px solid var(--border);padding:9px 14px;border-radius:20px;text-decoration:none;transition:all .15s ease;}
        .match-guide-links a:hover{border-color:var(--brand);color:var(--brand);background:var(--brand-soft);}'''

if anchor_css in content:
    content = content.replace(anchor_css, replacement_css, 1)
else:
    print('  [건너뜀] ko/index.html CSS 앵커를 찾지 못했습니다.')

anchor_html = '''                <h4 id="match-guide-title"></h4>
                <button id="restart-btn" class="btn btn-secondary">다시 테스트하기</button>
                <a href="/ko/precision/" class="btn" style="text-decoration:none;margin-top:10px;">🔬 더 정밀한 진단 받아보기 (12타입)</a>'''
replacement_html = '''                <h4 id="match-guide-title"></h4>
                <div class="match-guide-links">
                    <a href="/ko/guide/hair-color-guide.html">💇 헤어컬러 가이드</a>
                    <a href="/ko/guide/lipstick-color-guide.html">💄 립컬러 가이드</a>
                    <a href="/ko/guide/clothing-color-guide.html">👗 의상컬러 가이드</a>
                </div>
                <button id="restart-btn" class="btn btn-secondary">다시 테스트하기</button>
                <a href="/ko/precision/" class="btn" style="text-decoration:none;margin-top:10px;">🔬 더 정밀한 진단 받아보기 (12타입)</a>'''

if anchor_html in content:
    content = content.replace(anchor_html, replacement_html, 1)
    print('  -> ko/index.html 매칭 가이드 링크 추가 완료')
else:
    print('  [건너뜀] ko/index.html result-view 앵커를 찾지 못했습니다.')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
PYEOF_PATCH3

echo "  ko/precision/index.html 전체 갱신..."
cat > ko/precision/index.html <<'EOF_GPC'
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>정밀 퍼스널 컬러 진단 (12타입) | Find Your Personal Color</title>
    <meta name="description" content="17가지 질문으로 웜쿨, 명도, 채도까지 3차원으로 분석하는 정밀 퍼스널 컬러 진단. 봄/여름/가을/겨울을 각각 3타입씩, 총 12타입으로 세분화합니다.">
    <link rel="canonical" href="https://findyourpersonalcolor.com/ko/precision/">
    <meta name="robots" content="index, follow">
    <meta property="og:type" content="website">
    <meta property="og:title" content="정밀 퍼스널 컬러 진단 (12타입)">
    <meta property="og:description" content="17가지 질문으로 명도·채도까지 분석하는 정밀 진단. 12타입으로 세분화된 결과를 확인하세요.">
    <meta property="og:url" content="https://findyourpersonalcolor.com/ko/precision/">
    <meta property="og:image" content="https://findyourpersonalcolor.com/images/og-image.png">
    <meta property="og:locale" content="ko_KR">

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">

    <style>
        :root{
            --canvas:#F3EFE6; --card:#FBF9F4; --ink:#2B2420; --ink-soft:#6E6156; --ink-faint:#9A9082;
            --brand:#6B3F4D; --brand-soft:#EADFE1;
            --border:rgba(43,36,32,0.12); --border-strong:rgba(43,36,32,0.22);
        }
        *{box-sizing:border-box;}
        body{margin:0;background:var(--canvas);color:var(--ink);font-family:'Inter',-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased;line-height:1.6;}
        .serif{font-family:'Fraunces',serif;}
        .wrap{max-width:1080px;margin:0 auto;padding:0 24px;}
        a{color:inherit;}
        .hidden{display:none !important;}

        header{padding:26px 0 0;}
        .nav{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;}
        .logo{font-family:'Fraunces',serif;font-weight:600;font-size:1.25rem;letter-spacing:-0.01em;color:var(--ink);text-decoration:none;}
        .back-link{font-size:0.85rem;color:var(--ink-soft);text-decoration:none;}
        .back-link:hover{color:var(--brand);}

        .crumb{font-size:0.8rem;color:var(--ink-faint);margin:28px 0 0;}
        .crumb a{text-decoration:none;color:var(--ink-faint);}
        .crumb a:hover{color:var(--brand);}

        .intro{padding:20px 0 40px;text-align:center;max-width:640px;margin:0 auto;}
        .intro .tag{display:inline-block;font-size:0.7rem;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;padding:6px 14px;border-radius:999px;background:var(--brand-soft);color:var(--brand);margin-bottom:18px;}
        .intro h1{font-family:'Fraunces',serif;font-weight:500;font-size:2.1rem;margin:0 0 14px;letter-spacing:-0.01em;}
        .intro p{color:var(--ink-soft);font-size:0.98rem;}

        .card-panel{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:36px;max-width:640px;margin:0 auto 60px;}
        h3.panel-title{font-family:'Fraunces',serif;font-weight:500;font-size:1.3rem;margin:0 0 8px;text-align:center;}
        p.panel-sub{text-align:center;color:var(--ink-soft);font-size:0.92rem;margin:0 0 22px;}

        .btn{display:block;width:100%;padding:15px;background:var(--ink);color:var(--canvas);border:none;border-radius:10px;font-size:0.96rem;font-weight:600;font-family:'Inter',sans-serif;cursor:pointer;transition:all .15s ease;text-align:center;margin-top:14px;}
        .btn:hover{background:var(--brand);transform:translateY(-1px);}
        .btn-secondary{background:transparent;color:var(--ink);border:1px solid var(--border-strong);}
        .btn-secondary:hover{background:var(--border);color:var(--ink);}

        .progress-container{background:var(--border);border-radius:10px;height:6px;width:100%;margin-bottom:10px;overflow:hidden;}
        #p-progress{background:var(--brand);height:100%;width:0%;transition:width .3s ease;}
        .progress-label{text-align:right;font-size:0.75rem;color:var(--ink-faint);margin-bottom:14px;}
        #p-question-text{font-family:'Fraunces',serif;font-weight:500;font-size:1.1rem;text-align:center;margin:0 0 4px;}
        #p-answer-buttons{display:flex;flex-direction:column;gap:10px;margin-top:20px;}
        #p-answer-buttons .btn{background:var(--canvas);color:var(--ink);text-align:left;padding:15px 18px;border:1px solid var(--border);margin-top:0;font-weight:500;}
        #p-answer-buttons .btn:hover{border-color:var(--brand);background:var(--brand-soft);transform:none;}

        .badge{display:inline-block;padding:6px 16px;background:var(--ink);color:var(--canvas);border-radius:20px;font-weight:600;font-size:1.05rem;margin-bottom:6px;font-family:'Fraunces',serif;}
        #p-result-sub{text-align:center;color:var(--ink-faint);font-size:0.8rem;letter-spacing:0.05em;text-transform:uppercase;margin-bottom:16px;}
        #p-palette{display:flex;gap:14px;margin:18px 0;justify-content:center;}
        #p-result-desc{text-align:center;color:var(--ink-soft);font-size:0.94rem;}
        #p-result-tag{text-align:center;}
        .match-guide-links{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:18px 0;}
        .match-guide-links a{font-size:0.82rem;font-weight:600;color:var(--ink);background:var(--canvas);border:1px solid var(--border);padding:9px 14px;border-radius:20px;text-decoration:none;transition:all .15s ease;}
        .match-guide-links a:hover{border-color:var(--brand);color:var(--brand);background:var(--brand-soft);}

        .type-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;max-width:900px;margin:0 auto 28px;padding:0 24px;}
        .type-grid .t{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:12px 8px;text-align:center;font-size:0.78rem;color:var(--ink-soft);font-family:'Inter',sans-serif;cursor:pointer;transition:all .15s ease;}
        .type-grid .t:hover{border-color:var(--brand);color:var(--brand);background:var(--brand-soft);}
        .type-grid .t.active{background:var(--ink);color:var(--canvas);border-color:var(--ink);}
        @media (max-width:700px){.type-grid{grid-template-columns:repeat(2,1fr);}}

        footer{padding:40px 0 56px;text-align:center;}
        footer a{color:var(--ink-soft);text-decoration:none;font-size:0.85rem;}
        footer a:hover{color:var(--brand);}
    </style>
</head>
<body>
    <header class="wrap">
        <div class="nav">
            <a href="/ko/" class="logo">Find Your Personal Color</a>
            <a href="/ko/" class="back-link">&larr; 홈으로</a>
        </div>
    </header>

    <div class="wrap crumb"><a href="/ko/">홈</a> / 정밀 진단</div>

    <section class="intro">
        <span class="tag">PRECISION DIAGNOSIS · 무료</span>
        <h1 class="serif">정밀 퍼스널 컬러 진단<br>— 12타입</h1>
        <p>기본 4타입 진단이 웜/쿨만 본다면, 이 정밀 진단은 <strong>명도(밝기)</strong>와 <strong>채도(선명함)</strong>까지 더해 3차원으로 분석해요. 17개 질문, 약 3분 소요. 결제 없이 완전 무료로 이용하실 수 있어요.</p>
    </section>

    <section class="wrap" id="p-quiz-container">
        <div class="card-panel">
            <div id="p-start-view">
                <h3 class="panel-title">🎨 정밀 진단 시작하기</h3>
                <p class="panel-sub">17개 질문에 답하면 봄/여름/가을/겨울 각 3타입씩, 총 12타입 중 나의 타입을 알려드려요.</p>
                <button id="p-start-btn" class="btn">정밀 진단 시작하기 (무료)</button>
            </div>

            <div id="p-question-view" class="hidden">
                <div class="progress-container"><div id="p-progress"></div></div>
                <div class="progress-label" id="p-progress-label">1 / 17</div>
                <h3 id="p-question-text">Question Loading...</h3>
                <div id="p-answer-buttons"></div>
            </div>

            <div id="p-result-view" class="hidden">
                <h3 class="panel-title">🎉 당신의 정밀 진단 결과</h3>
                <div id="p-result-tag"></div>
                <div id="p-result-sub"></div>
                <p id="p-result-desc"></p>
                <div id="p-palette"></div>
                <div class="match-guide-links">
                    <a href="/ko/guide/hair-color-guide.html">💇 헤어컬러 가이드</a>
                    <a href="/ko/guide/lipstick-color-guide.html">💄 립컬러 가이드</a>
                    <a href="/ko/guide/clothing-color-guide.html">👗 의상컬러 가이드</a>
                </div>
                <button id="p-restart-btn" class="btn btn-secondary">다시 진단하기</button>
            </div>
        </div>
    </section>

    <section class="wrap" style="text-align:center;margin-bottom:8px;">
        <h2 class="serif" style="font-size:1.3rem;">12가지 타입 한눈에 보기</h2>
        <p style="color:var(--ink-soft);font-size:0.85rem;margin:6px 0 0;">타입을 눌러보면 팔레트와 설명을 확인할 수 있어요</p>
    </section>
    <div class="type-grid" id="p-type-grid">
        <button type="button" class="t" data-type="lightSpring">라이트 스프링</button><button type="button" class="t" data-type="trueSpring">트루 스프링</button><button type="button" class="t" data-type="brightSpring">브라이트 스프링</button><button type="button" class="t" data-type="lightSummer">라이트 서머</button>
        <button type="button" class="t" data-type="trueSummer">트루 서머</button><button type="button" class="t" data-type="softSummer">소프트 서머</button><button type="button" class="t" data-type="softAutumn">소프트 오텀</button><button type="button" class="t" data-type="trueAutumn">트루 오텀</button>
        <button type="button" class="t" data-type="deepAutumn">딥 오텀</button><button type="button" class="t" data-type="deepWinter">딥 윈터</button><button type="button" class="t" data-type="trueWinter">트루 윈터</button><button type="button" class="t" data-type="brightWinter">브라이트 윈터</button>
    </div>

    <section class="wrap" style="max-width:640px;margin:0 auto 60px;">
        <div class="card-panel" id="p-type-detail" style="display:none;">
            <div id="p-type-detail-tag" style="text-align:center;"></div>
            <div id="p-type-detail-sub" style="text-align:center;color:var(--ink-faint);font-size:0.8rem;letter-spacing:0.05em;text-transform:uppercase;margin-bottom:16px;"></div>
            <p id="p-type-detail-desc" style="text-align:center;color:var(--ink-soft);font-size:0.94rem;"></p>
            <div id="p-type-detail-palette" style="display:flex;gap:14px;margin:18px 0;justify-content:center;"></div>
        </div>
    </section>

    <footer class="wrap">
        <a href="/ko/">← 기본 진단으로 돌아가기</a>
    </footer>

    <script src="precision.js"></script>
</body>
</html>
EOF_GPC

echo "5/5 sitemap.xml 패치 (clothing-color-guide.html URL 추가)..."
python3 - <<'PYEOF_PATCH4'
path = 'sitemap.xml'
with open(path, encoding='utf-8') as f:
    content = f.read()

anchor = '''    <loc>https://findyourpersonalcolor.com/ko/guide/hair-color-guide.html</loc>
    <lastmod>2026-07-21</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
  <url>
    <loc>https://findyourpersonalcolor.com/ko/guide/interview-wedding-styling.html</loc>'''

replacement = '''    <loc>https://findyourpersonalcolor.com/ko/guide/hair-color-guide.html</loc>
    <lastmod>2026-07-21</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
  <url>
    <loc>https://findyourpersonalcolor.com/ko/guide/clothing-color-guide.html</loc>
    <lastmod>2026-08-10</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
  <url>
    <loc>https://findyourpersonalcolor.com/ko/guide/interview-wedding-styling.html</loc>'''

if anchor in content:
    content = content.replace(anchor, replacement, 1)
    print('  -> sitemap.xml 패치 완료')
else:
    print('  [건너뜀] sitemap.xml 앵커를 찾지 못했습니다.')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
PYEOF_PATCH4

echo "커밋 및 푸시..."
git add -A
git commit -m "Add clothing color guide, cross-link hair/lip/clothing style guides, surface them as a category on guide index, and link them from both diagnosis result screens"
git push

echo "완료. Vercel이 GitHub 연동을 통해 자동으로 재배포합니다."
echo "배포 확인: https://findyourpersonalcolor.com/ko/guide/"
