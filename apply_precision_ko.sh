#!/usr/bin/env bash
set -e

# ==============================================================
# Find Your Personal Color -- 정밀 진단(12타입) 신규 추가
# ko/precision/ 폴더 신설 + ko/index.html, sitemap.xml 패치
# Run this from the ROOT of your cloned repo (global-personal-color/)
# ==============================================================

echo "1/4 ko/precision/ 폴더 생성 및 파일 작성..."
mkdir -p ko/precision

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

        .type-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;max-width:900px;margin:0 auto 60px;padding:0 24px;}
        .type-grid .t{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:12px 8px;text-align:center;font-size:0.78rem;color:var(--ink-soft);}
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
        <span class="tag">PRECISION DIAGNOSIS</span>
        <h1 class="serif">정밀 퍼스널 컬러 진단<br>— 12타입</h1>
        <p>기본 4타입 진단이 웜/쿨만 본다면, 이 정밀 진단은 <strong>명도(밝기)</strong>와 <strong>채도(선명함)</strong>까지 더해 3차원으로 분석해요. 17개 질문, 약 3분 소요.</p>
    </section>

    <section class="wrap" id="p-quiz-container">
        <div class="card-panel">
            <div id="p-start-view">
                <h3 class="panel-title">🎨 정밀 진단 시작하기</h3>
                <p class="panel-sub">17개 질문에 답하면 봄/여름/가을/겨울 각 3타입씩, 총 12타입 중 나의 타입을 알려드려요.</p>
                <button id="p-start-btn" class="btn">정밀 진단 시작하기</button>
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
                <button id="p-restart-btn" class="btn btn-secondary">다시 진단하기</button>
            </div>
        </div>
    </section>

    <section class="wrap" style="text-align:center;margin-bottom:20px;">
        <h2 class="serif" style="font-size:1.3rem;">12가지 타입 한눈에 보기</h2>
    </section>
    <div class="type-grid">
        <div class="t">라이트 스프링</div><div class="t">트루 스프링</div><div class="t">브라이트 스프링</div><div class="t">라이트 서머</div>
        <div class="t">트루 서머</div><div class="t">소프트 서머</div><div class="t">소프트 오텀</div><div class="t">트루 오텀</div>
        <div class="t">딥 오텀</div><div class="t">딥 윈터</div><div class="t">트루 윈터</div><div class="t">브라이트 윈터</div>
    </div>

    <footer class="wrap">
        <a href="/ko/">← 기본 진단으로 돌아가기</a>
    </footer>

    <script src="precision.js"></script>
</body>
</html>
EOF_GPC

cat > ko/precision/precision.js <<'EOF_GPC'
// ============================================================
// 정밀 퍼스널 컬러 진단 (12타입)
// 17개 질문 → 웜/쿨(5문항), 명도 라이트/딥(6문항), 채도 브라이트/소프트(6문항)
// → 3축 점수를 정규화(-1~1)한 뒤, 12개 타입 좌표에 최근접 이웃(nearest-neighbor) 매칭
//
// 좌표 설계 노트 (재설계 버전):
// 이전 nested if-else 방식은 "트루 윈터"가 조건 분기상 도달 불가능한 버그가 있었음.
// → 3축(warm, value, chroma) 좌표 + 유클리드 거리 최근접 이웃 방식으로 교체.
// → node 시뮬레이션으로 전체 점수 조합(6×7×7=294가지)을 전수 검사해서
//    12개 타입이 전부 최소 1개 이상의 조합에서 선택되는 것을 확인함 (12/12 도달 가능).
// ============================================================

const questions = [
    {
        question: "1. 손목 안쪽 정맥 색깔은 어느 쪽에 가깝나요?",
        answers: [
            { text: "초록빛이 도는 정맥", score: { warm: 1 } },
            { text: "파란빛/보랏빛이 도는 정맥", score: { warm: -1 } }
        ]
    },
    {
        question: "2. 어릴 때(유아기) 머리카락 색은 어땠나요?",
        answers: [
            { text: "밝은 갈색이나 금발에 가까웠다", score: { value: 1 } },
            { text: "진한 갈색이나 검정에 가까웠다", score: { value: -1 } }
        ]
    },
    {
        question: "3. 선명한 원색(빨강, 파랑 등) 옷을 입으면?",
        answers: [
            { text: "생기 있어 보이고 잘 받는다는 말을 듣는다", score: { chroma: 1 } },
            { text: "부담스럽거나 촌스러워 보인다는 말을 듣는다", score: { chroma: -1 } }
        ]
    },
    {
        question: "4. 골드와 실버 액세서리 중 피부를 더 살려주는 쪽은?",
        answers: [
            { text: "골드 — 피부가 화사해 보인다", score: { warm: 1 } },
            { text: "실버 — 피부가 맑고 투명해 보인다", score: { warm: -1 } }
        ]
    },
    {
        question: "5. 지금 자연 모발 색의 명도(밝기)는 어느 쪽에 가깝나요?",
        answers: [
            { text: "전체적으로 밝은 편이다", score: { value: 1 } },
            { text: "전체적으로 어두운 편이다", score: { value: -1 } }
        ]
    },
    {
        question: "6. 눈동자와 흰자의 대비는 어떤가요?",
        answers: [
            { text: "대비가 뚜렷해서 눈이 또렷해 보인다", score: { chroma: 1 } },
            { text: "대비가 부드러워서 눈매가 은은한 편이다", score: { chroma: -1 } }
        ]
    },
    {
        question: "7. 화이트 셔츠를 입었을 때 얼굴이 더 좋아 보이는 쪽은?",
        answers: [
            { text: "아이보리 · 크림 화이트", score: { warm: 1 } },
            { text: "퓨어 화이트 · 블루 화이트", score: { warm: -1 } }
        ]
    },
    {
        question: "8. 화장을 안 한 맨얼굴일 때 이목구비의 존재감은?",
        answers: [
            { text: "눈썹, 입술 색이 연해서 흐릿한 편이다", score: { value: 1 } },
            { text: "이목구비가 진하고 뚜렷한 편이다", score: { value: -1 } }
        ]
    },
    {
        question: "9. 뮤트·그레이시 톤(카키, 그레이베이지 등) 옷을 입으면?",
        answers: [
            { text: "칙칙하고 생기 없어 보인다", score: { chroma: 1 } },
            { text: "자연스럽고 세련되어 보인다", score: { chroma: -1 } }
        ]
    },
    {
        question: "10. 햇볕 아래 오래 있으면 피부는 보통?",
        answers: [
            { text: "잘 타서 갈색으로 그을리는 편이다", score: { warm: 1 } },
            { text: "잘 타지 않고 쉽게 붉어지는 편이다", score: { warm: -1 } }
        ]
    },
    {
        question: "11. 눈동자 색은 어느 쪽에 가깝나요?",
        answers: [
            { text: "연한 갈색 · 헤이즐 · 그레이 계열", score: { value: 1 } },
            { text: "짙은 갈색 · 블랙에 가까운 계열", score: { value: -1 } }
        ]
    },
    {
        question: "12. 화장을 안 했을 때 이목구비 전체의 대비감은?",
        answers: [
            { text: "이목구비 대비가 강한 편이다", score: { chroma: 1 } },
            { text: "전체적으로 부드럽고 은은한 편이다", score: { chroma: -1 } }
        ]
    },
    {
        question: "13. 자연광 아래에서 얼굴빛이 도는 톤은?",
        answers: [
            { text: "노란빛 · 황금빛이 돈다", score: { warm: 1 } },
            { text: "핑크빛 · 푸른빛이 돈다", score: { warm: -1 } }
        ]
    },
    {
        question: "14. 피부 톤 자체의 명도는 어느 쪽에 가깝나요?",
        answers: [
            { text: "전체적으로 밝고 화사한 편이다", score: { value: 1 } },
            { text: "전체적으로 깊고 어두운 편이다", score: { value: -1 } }
        ]
    },
    {
        question: "15. 화려한 패턴이나 비비드한 컬러 조합을 시도하면?",
        answers: [
            { text: "잘 어울리고 소화가 된다는 말을 듣는다", score: { chroma: 1 } },
            { text: "과해 보인다는 말을 듣는다", score: { chroma: -1 } }
        ]
    },
    {
        question: "16. 짙은 색(네이비, 차콜 등) 옷을 입으면 얼굴이?",
        answers: [
            { text: "함께 죽어 보이고 칙칙해진다", score: { value: 1 } },
            { text: "오히려 또렷하게 살아난다", score: { value: -1 } }
        ]
    },
    {
        question: "17. 파스텔톤(라벤더, 베이비핑크 등) 옷을 입으면?",
        answers: [
            { text: "밋밋하고 존재감이 없어 보인다", score: { chroma: 1 } },
            { text: "은은하고 잘 어울린다는 말을 듣는다", score: { chroma: -1 } }
        ]
    }
];

// 12개 타입 좌표 (정규화 -1~1: warm=웜↔쿨, value=라이트↔딥, chroma=브라이트↔소프트)
// node 시뮬레이션으로 294개 점수 조합 전수 검사 → 12/12 전부 도달 가능 확인됨.
const typeCoords = {
    lightSpring:   { warm: 0.55, value: 1.00, chroma: 0.35 },
    trueSpring:    { warm: 0.65, value: 0.50, chroma: 0.60 },
    brightSpring:  { warm: 0.45, value: 0.35, chroma: 1.00 },

    lightSummer:   { warm: -0.45, value: 1.00, chroma: -0.35 },
    trueSummer:    { warm: -0.65, value: 0.50, chroma: -0.60 },
    softSummer:    { warm: -0.45, value: 0.35, chroma: -1.00 },

    softAutumn:    { warm: 0.45, value: -0.35, chroma: -1.00 },
    trueAutumn:    { warm: 0.65, value: -0.50, chroma: -0.60 },
    deepAutumn:    { warm: 0.45, value: -1.00, chroma: -0.35 },

    deepWinter:    { warm: -0.45, value: -1.00, chroma: 0.35 },
    trueWinter:    { warm: -0.65, value: -0.50, chroma: 0.60 },
    brightWinter:  { warm: -0.45, value: -0.35, chroma: 1.00 }
};

const results = {
    lightSpring: {
        title: "라이트 스프링", sub: "Light Spring",
        desc: "봄의 따뜻함에 여름의 맑고 밝은 느낌이 더해진 타입이에요. 화사하고 가벼운 파스텔 계열이 잘 어울려요.",
        colors: ["#FFB7A0", "#FFD966", "#8FD9A8", "#FFE8C2"]
    },
    trueSpring: {
        title: "트루 스프링", sub: "True Spring",
        desc: "생기 넘치고 따뜻한 정통 봄 웜톤이에요. 선명하면서도 밝은 컬러가 얼굴에 활력을 더해줘요.",
        colors: ["#FF7F50", "#FFC72C", "#7CB342", "#2EC4B6"]
    },
    brightSpring: {
        title: "브라이트 스프링", sub: "Bright Spring",
        desc: "봄의 따뜻함에 겨울의 선명함이 더해진 타입이에요. 쨍하고 클리어한 컬러를 자신 있게 소화할 수 있어요.",
        colors: ["#FF4F4F", "#FFD500", "#00A86B", "#FF3F8E"]
    },
    lightSummer: {
        title: "라이트 서머", sub: "Light Summer",
        desc: "여름의 시원함에 봄의 밝은 느낌이 더해진 타입이에요. 연하고 부드러운 파스텔 톤이 가장 잘 어울려요.",
        colors: ["#A9C6E8", "#C9B8E8", "#EBB6C6", "#D6D6D6"]
    },
    trueSummer: {
        title: "트루 서머", sub: "True Summer",
        desc: "맑고 우아한 정통 여름 쿨톤이에요. 차분하면서 부드러운 중간 톤 컬러가 은은한 분위기를 살려줘요.",
        colors: ["#7A9CC6", "#B08CA6", "#93A98C", "#6E7C8C"]
    },
    softSummer: {
        title: "소프트 서머", sub: "Soft Summer",
        desc: "여름의 시원함에 가을의 부드러움이 더해진 타입이에요. 채도가 낮은 뮤트 톤이 세련된 인상을 만들어줘요.",
        colors: ["#C4A6A6", "#7FA3A3", "#B0A090", "#A79BC4"]
    },
    softAutumn: {
        title: "소프트 오텀", sub: "Soft Autumn",
        desc: "가을의 따뜻함에 여름의 부드러움이 더해진 타입이에요. 은은하고 차분한 뮤트 컬러가 자연스럽게 어울려요.",
        colors: ["#A9A05C", "#C97B5A", "#C9A876", "#8A9A6E"]
    },
    trueAutumn: {
        title: "트루 오텀", sub: "True Autumn",
        desc: "깊고 풍부한 정통 가을 웜톤이에요. 대지를 닮은 컬러들이 고급스럽고 편안한 분위기를 완성해줘요.",
        colors: ["#B5541A", "#D0A21C", "#556B2F", "#5C3A21"]
    },
    deepAutumn: {
        title: "딥 오텀", sub: "Deep Autumn",
        desc: "가을의 따뜻함에 겨울의 깊이감이 더해진 타입이에요. 짙고 농밀한 컬러가 진한 존재감을 만들어줘요.",
        colors: ["#6E2A2A", "#4A5320", "#7A3B1E", "#2E1F16"]
    },
    deepWinter: {
        title: "딥 윈터", sub: "Deep Winter",
        desc: "겨울의 시원함에 가을의 깊이감이 더해진 타입이에요. 짙고 진한 컬러가 카리스마 있는 분위기를 완성해줘요.",
        colors: ["#0B1E3D", "#1A1A1A", "#5E0B25", "#04402C"]
    },
    trueWinter: {
        title: "트루 윈터", sub: "True Winter",
        desc: "선명하고 모던한 정통 겨울 쿨톤이에요. 블랙&화이트를 포함한 강렬한 컬러 대비가 잘 어울려요.",
        colors: ["#000000", "#FFFFFF", "#1E3FCC", "#D6001C"]
    },
    brightWinter: {
        title: "브라이트 윈터", sub: "Bright Winter",
        desc: "겨울의 시원함에 봄의 선명함이 더해진 타입이에요. 비비드하고 쨍한 컬러가 또렷한 인상을 만들어줘요.",
        colors: ["#FF1F8E", "#00C8E0", "#7A2FE0", "#F5F7FA"]
    }
};

let currentQuestionIndex = 0;
let userScores = { warm: 0, value: 0, chroma: 0 };

const startView = document.getElementById('p-start-view');
const questionView = document.getElementById('p-question-view');
const resultView = document.getElementById('p-result-view');
const questionText = document.getElementById('p-question-text');
const answerButtons = document.getElementById('p-answer-buttons');
const progressBar = document.getElementById('p-progress');
const progressLabel = document.getElementById('p-progress-label');

document.getElementById('p-start-btn').addEventListener('click', startQuiz);
document.getElementById('p-restart-btn').addEventListener('click', startQuiz);

function startQuiz() {
    currentQuestionIndex = 0;
    userScores = { warm: 0, value: 0, chroma: 0 };
    startView.classList.add('hidden');
    resultView.classList.add('hidden');
    questionView.classList.remove('hidden');
    showQuestion();
}

function showQuestion() {
    resetButtons();
    const current = questions[currentQuestionIndex];
    questionText.innerText = current.question;
    progressBar.style.width = `${(currentQuestionIndex / questions.length) * 100}%`;
    progressLabel.innerText = `${currentQuestionIndex + 1} / ${questions.length}`;

    current.answers.forEach(answer => {
        const button = document.createElement('button');
        button.innerText = answer.text;
        button.classList.add('btn');
        button.addEventListener('click', () => selectAnswer(answer.score));
        answerButtons.appendChild(button);
    });
}

function resetButtons() {
    while (answerButtons.firstChild) {
        answerButtons.removeChild(answerButtons.firstChild);
    }
}

function selectAnswer(score) {
    for (const key in score) {
        if (userScores.hasOwnProperty(key)) userScores[key] += score[key];
    }
    currentQuestionIndex++;
    if (currentQuestionIndex < questions.length) {
        showQuestion();
    } else {
        showResult();
    }
}

// 5개 웜/쿨 문항 → -5~5, 6개 명도 문항 → -6~6, 6개 채도 문항 → -6~6 을 각각 -1~1로 정규화한 뒤
// 유클리드 거리 기준으로 가장 가까운 타입을 찾는다.
function classify(scores) {
    const point = {
        warm: scores.warm / 5,
        value: scores.value / 6,
        chroma: scores.chroma / 6
    };

    let bestKey = null;
    let bestDist = Infinity;
    for (const key in typeCoords) {
        const t = typeCoords[key];
        const d = (t.warm - point.warm) ** 2 + (t.value - point.value) ** 2 + (t.chroma - point.chroma) ** 2;
        if (d < bestDist) {
            bestDist = d;
            bestKey = key;
        }
    }
    return bestKey;
}

function showResult() {
    questionView.classList.add('hidden');
    resultView.classList.remove('hidden');
    progressBar.style.width = '100%';

    const typeKey = classify(userScores);
    const data = results[typeKey];

    document.getElementById('p-result-tag').innerHTML = `<span class="badge">${data.title}</span>`;
    document.getElementById('p-result-sub').innerText = data.sub;
    document.getElementById('p-result-desc').innerText = data.desc;

    const paletteZone = document.getElementById('p-palette');
    paletteZone.innerHTML = "";
    data.colors.forEach(clr => {
        const circle = document.createElement('div');
        circle.style.width = "44px";
        circle.style.height = "44px";
        circle.style.borderRadius = "50%";
        circle.style.backgroundColor = clr;
        circle.style.boxShadow = "0 3px 6px rgba(0,0,0,0.12)";
        paletteZone.appendChild(circle);
    });

    document.getElementById('p-quiz-container').scrollIntoView({ behavior: 'smooth' });
}
EOF_GPC

echo "2/4 ko/index.html 패치 (결과화면 CTA 버튼 + 푸터 링크 추가)..."
python3 - <<'PYEOF_PATCH'
import io
path = 'ko/index.html'
with open(path, encoding='utf-8') as f:
    content = f.read()

anchor1 = '''                <button id="restart-btn" class="btn btn-secondary">다시 테스트하기</button>
            </div>'''
replacement1 = '''                <button id="restart-btn" class="btn btn-secondary">다시 테스트하기</button>
                <a href="/ko/precision/" class="btn" style="text-decoration:none;margin-top:10px;">🔬 더 정밀한 진단 받아보기 (12타입)</a>
            </div>'''

if anchor1 not in content:
    raise SystemExit('[patch 실패] result-view의 restart-btn 앵커를 찾지 못했습니다. ko/index.html이 변경되었을 수 있어요. 수동으로 확인해주세요.')
content = content.replace(anchor1, replacement1, 1)

anchor2 = '''        <div class="flinks">
            <a href="/ko/guide/">가이드</a>
            <a href="/ko/about.html">서비스 소개</a>'''
replacement2 = '''        <div class="flinks">
            <a href="/ko/precision/">정밀 진단</a>
            <a href="/ko/guide/">가이드</a>
            <a href="/ko/about.html">서비스 소개</a>'''

if anchor2 not in content:
    raise SystemExit('[patch 실패] footer flinks 앵커를 찾지 못했습니다. ko/index.html이 변경되었을 수 있어요. 수동으로 확인해주세요.')
content = content.replace(anchor2, replacement2, 1)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print('  -> ko/index.html 패치 완료')
PYEOF_PATCH

echo "3/4 sitemap.xml 패치 (/ko/precision/ URL 추가)..."
python3 - <<'PYEOF_PATCH2'
path = 'sitemap.xml'
with open(path, encoding='utf-8') as f:
    content = f.read()

anchor = '''    <xhtml:link rel="alternate" hreflang="x-default" href="https://findyourpersonalcolor.com/en/"/>
  </url>
  <url>
    <loc>https://findyourpersonalcolor.com/en/</loc>'''

replacement = '''    <xhtml:link rel="alternate" hreflang="x-default" href="https://findyourpersonalcolor.com/en/"/>
  </url>
  <url>
    <loc>https://findyourpersonalcolor.com/ko/precision/</loc>
    <lastmod>2026-08-10</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
    <xhtml:link rel="alternate" hreflang="ko" href="https://findyourpersonalcolor.com/ko/precision/"/>
  </url>
  <url>
    <loc>https://findyourpersonalcolor.com/en/</loc>'''

if anchor not in content:
    raise SystemExit('[patch 실패] sitemap.xml에서 ko 홈 -> en 홈 경계 앵커를 찾지 못했습니다. 수동으로 확인해주세요.')
content = content.replace(anchor, replacement, 1)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print('  -> sitemap.xml 패치 완료')
PYEOF_PATCH2

echo "4/4 커밋 및 푸시..."
git add -A
git commit -m "Add precision (12-type) color diagnosis: ko/precision/ page, homepage CTA link, sitemap entry"
git push

echo "완료. Vercel이 GitHub 연동을 통해 자동으로 재배포합니다."
echo "배포 확인: https://findyourpersonalcolor.com/ko/precision/"
