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

// ============================================================
// 12타입 한눈에 보기 그리드 — 퀴즈 결과와 무관하게, 각 타입 버튼을 누르면
// 아래 상세 패널에 팔레트+설명을 보여준다. (기존 results 데이터 재사용)
// ============================================================
const typeGrid = document.getElementById('p-type-grid');
const typeDetail = document.getElementById('p-type-detail');

if (typeGrid && typeDetail) {
    typeGrid.addEventListener('click', (e) => {
        const btn = e.target.closest('.t');
        if (!btn) return;

        typeGrid.querySelectorAll('.t').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');

        const data = results[btn.dataset.type];
        if (!data) return;

        document.getElementById('p-type-detail-tag').innerHTML = `<span class="badge">${data.title}</span>`;
        document.getElementById('p-type-detail-sub').innerText = data.sub;
        document.getElementById('p-type-detail-desc').innerText = data.desc;

        const zone = document.getElementById('p-type-detail-palette');
        zone.innerHTML = "";
        data.colors.forEach(clr => {
            const circle = document.createElement('div');
            circle.style.width = "44px";
            circle.style.height = "44px";
            circle.style.borderRadius = "50%";
            circle.style.backgroundColor = clr;
            circle.style.boxShadow = "0 3px 6px rgba(0,0,0,0.12)";
            zone.appendChild(circle);
        });

        typeDetail.style.display = "block";
        typeDetail.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
}
