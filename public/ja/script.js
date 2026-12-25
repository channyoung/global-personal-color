const questions = [
    {
        question: "1. 顔の近くに着けて、肌がきれいに見えるのはどちらですか？",
        answers: [
            { text: "ゴールド。肌が健康的に見える", score: { warm: 2, cool: 0 } },
            { text: "シルバー。肌が澄んで見える", score: { warm: 0, cool: 2 } }
        ]
    },
    {
        question: "2. 日ざしの強いところに長くいると、肌はどうなりますか？",
        answers: [
            { text: "小麦色に焼けやすい", score: { warm: 1, cool: 0 } },
            { text: "焼けるより先に赤くなりやすい", score: { warm: 0, cool: 1 } }
        ]
    },
    {
        question: "3. まわりの人からよく言われる印象は？",
        answers: [
            { text: "やわらかい、親しみやすい", score: { warm: 1, cool: 0 } },
            { text: "きりっとしている、クール", score: { warm: 0, cool: 1 } }
        ]
    },
    {
        question: "4. 地毛と瞳の色はどちらに近いですか？",
        answers: [
            { text: "明るめの茶色、暖かみのある茶色", score: { warm: 1, cool: 0 } },
            { text: "黒、赤みのない暗いこげ茶", score: { warm: 0, cool: 1 } }
        ]
    }
];

const results = {
    spring: { title: "イエベ春", desc: "暖かくて明るい、澄んだ色から試してみてください。顔の近くには、ピーチ、コーラル、明るいキャメルが向いています。", colors: ["#FF6B6B", "#FFD93D", "#6BCB77", "#4D96FF"] },
    summer: { title: "ブルベ夏", desc: "涼しげでやわらかい色から試してみてください。顔の近くには、ラベンダー、ローズ、パウダーブルーが向いています。", colors: ["#E8A0BF", "#B9F3FC", "#A7BBC7", "#E1E5EA"] },
    autumn: { title: "イエベ秋", desc: "暖かくて深みのある色から試してみてください。顔の近くには、オリーブ、テラコッタ、チョコレートブラウンが向いています。", colors: ["#826F66", "#B85C38", "#5C3D2E", "#E0C097"] },
    winter: { title: "ブルベ冬", desc: "冷たくてはっきりした色から試してみてください。顔の近くには、真っ白、ネイビー、ロイヤルブルーが向いています。", colors: ["#000000", "#FFFFFF", "#1A1A40", "#7A0BC0"] }
};

let currentQuestionIndex = 0;
let userScores = { warm: 0, cool: 0 };
let localStream = null;

const startView = document.getElementById('start-view');
const questionView = document.getElementById('question-view');
const resultView = document.getElementById('result-view');
const questionText = document.getElementById('question-text');
const answerButtons = document.getElementById('answer-buttons');
const progressBar = document.getElementById('progress');

const initCamBtn = document.getElementById('init-cam-btn');
const cameraZone = document.getElementById('camera-zone');
const cameraLoading = document.getElementById('camera-loading');
const webcam = document.getElementById('webcam');
const captureBtn = document.getElementById('capture-btn');
const calcCanvas = document.getElementById('calc-canvas');

const triggerFileBtn = document.getElementById('trigger-file-btn');
const imageFileInput = document.getElementById('image-file-input');

document.getElementById('start-btn').addEventListener('click', startQuiz);
document.getElementById('restart-btn').addEventListener('click', startQuiz);

function startQuiz() {
    stopCamera();
    currentQuestionIndex = 0;
    userScores = { warm: 0, cool: 0 };
    startView.classList.add('hidden');
    resultView.classList.add('hidden');
    questionView.classList.remove('hidden');
    showQuestion();
}

function showQuestion() {
    resetState();
    const currentQuestion = questions[currentQuestionIndex];
    questionText.innerText = currentQuestion.question;
    progressBar.style.width = `${(currentQuestionIndex / questions.length) * 100}%`;

    currentQuestion.answers.forEach(answer => {
        const button = document.createElement('button');
        button.innerText = answer.text;
        button.classList.add('btn');
        button.addEventListener('click', () => selectAnswer(answer.score));
        answerButtons.appendChild(button);
    });
}

function resetState() {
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

function showResult(forcedTone = null) {
    questionView.classList.add('hidden');
    resultView.classList.remove('hidden');
    startView.classList.add('hidden');
    progressBar.style.width = '100%';

    let finalTone = "spring";
    if (forcedTone) {
        finalTone = forcedTone;
    } else {
        if (userScores.warm >= userScores.cool) {
            finalTone = userScores.warm > 3 ? "autumn" : "spring";
        } else {
            finalTone = userScores.cool > 3 ? "winter" : "summer";
        }
    }

    const resultData = results[finalTone];
    document.getElementById('result-tags').innerHTML = `<span class="badge">${resultData.title}</span>`;

    document.getElementById('best-color-title').innerText = "まず試したい色";
    document.getElementById('match-guide-title').innerText = "次に見るページ";
    const L = {"spring": ["イエベ春", "spring-warm", [["light-spring", "イエベ春ライト"], ["true-spring", "イエベ春トゥルー"], ["bright-spring", "イエベ春ブライト"]]], "summer": ["ブルベ夏", "summer-cool", [["light-summer", "ブルベ夏ライト"], ["true-summer", "ブルベ夏トゥルー"], ["soft-summer", "ブルベ夏ソフト"]]], "autumn": ["イエベ秋", "autumn-warm", [["soft-autumn", "イエベ秋ソフト"], ["true-autumn", "イエベ秋トゥルー"], ["deep-autumn", "イエベ秋ディープ"]]], "winter": ["ブルベ冬", "winter-cool", [["deep-winter", "ブルベ冬ディープ"], ["true-winter", "ブルベ冬トゥルー"], ["bright-winter", "ブルベ冬ブライト"]]]}[finalTone];
    document.getElementById('next-links').innerHTML = `<a href="/ja/precision/"><strong>${L[0]}の3タイプのどれかを調べる（12タイプ診断）</strong></a><br>色見本を見る：` + L[2].map(x => `<a href="/ja/precision/#${x[0]}">${x[1]}</a>`).join('、') + `<br><a href="/ja/guide/${L[1]}-guide.html">${L[0]}のガイドを読む</a>`;
    document.getElementById('result-description').innerText = resultData.desc;

    const paletteZone = document.getElementById('color-palette-display');
    paletteZone.innerHTML = "";
    resultData.colors.forEach(clr => {
        const circle = document.createElement('div');
        circle.style.width = "50px";
        circle.style.height = "50px";
        circle.style.borderRadius = "50%";
        circle.style.backgroundColor = clr;
        circle.style.boxShadow = "0 3px 6px rgba(0,0,0,0.1)";
        paletteZone.appendChild(circle);
    });

    document.getElementById('quiz-container').scrollIntoView({ behavior: 'smooth' });
}

initCamBtn.addEventListener('click', async () => {
    try {
        localStream = await navigator.mediaDevices.getUserMedia({
            video: { facingMode: "user", width: { ideal: 640 }, height: { ideal: 480 } },
            audio: false
        });
        webcam.srcObject = localStream;
        initCamBtn.classList.add('hidden');
        triggerFileBtn.classList.add('hidden');
        cameraZone.classList.remove('hidden');
    } catch (err) {
        alert(camErrorMsg);
        console.error(err);
    }
});

captureBtn.addEventListener('click', () => {
    if (!localStream) return;

    cameraZone.classList.add('hidden');
    cameraLoading.classList.remove('hidden');

    const ctx = calcCanvas.getContext('2d');
    calcCanvas.width = webcam.videoWidth || 640;
    calcCanvas.height = webcam.videoHeight || 480;

    ctx.translate(calcCanvas.width, 0);
    ctx.scale(-1, 1);
    ctx.drawImage(webcam, 0, 0, calcCanvas.width, calcCanvas.height);

    analyzeCanvasPixels(ctx, calcCanvas.width, calcCanvas.height);
});

triggerFileBtn.addEventListener('click', () => {
    imageFileInput.click();
});

imageFileInput.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (!file) return;

    stopCamera();
    initCamBtn.classList.add('hidden');
    triggerFileBtn.classList.add('hidden');
    cameraLoading.classList.remove('hidden');

    const img = new Image();
    img.src = URL.createObjectURL(file);
    img.onload = () => {
        const ctx = calcCanvas.getContext('2d');
        const maxDim = 640;
        let w = img.width;
        let h = img.height;
        if (w > maxDim || h > maxDim) {
            if (w > h) { h = (maxDim / w) * h; w = maxDim; }
            else { w = (maxDim / h) * w; h = maxDim; }
        }

        calcCanvas.width = w;
        calcCanvas.height = h;
        ctx.drawImage(img, 0, 0, w, h);

        analyzeCanvasPixels(ctx, w, h);
        URL.revokeObjectURL(img.src);
        imageFileInput.value = "";
    };
});

function analyzeCanvasPixels(ctx, width, height) {
    const sampleWidth = Math.min(80, width);
    const sampleHeight = Math.min(80, height);
    const sampleX = Math.floor(width / 2) - Math.floor(sampleWidth / 2);
    const sampleY = Math.floor(height / 2) - Math.floor(sampleHeight / 2);

    const imgData = ctx.getImageData(sampleX, sampleY, sampleWidth, sampleHeight);
    const data = imgData.data;

    let rSum = 0, gSum = 0, bSum = 0, totalPixels = 0;
    for (let i = 0; i < data.length; i += 4) {
        rSum += data[i];
        gSum += data[i+1];
        bSum += data[i+2];
        totalPixels++;
    }

    const avgR = rSum / totalPixels;
    const avgG = gSum / totalPixels;
    const avgB = bSum / totalPixels;

    const warmValue = (avgR * 0.5 + avgG * 0.5) - avgB;
    let computedTone = "spring";

    if (warmValue > 35) {
        computedTone = avgR > 180 ? "spring" : "autumn";
    } else {
        computedTone = (avgR + avgG + avgB) / 3 > 150 ? "summer" : "winter";
    }

    setTimeout(() => {
        cameraLoading.classList.add('hidden');
        initCamBtn.classList.remove('hidden');
        triggerFileBtn.classList.remove('hidden');
        showResult(computedTone);
    }, 1300);
}

function stopCamera() {
    if (localStream) {
        localStream.getTracks().forEach(track => track.stop());
        localStream = null;
    }
    webcam.srcObject = null;
    cameraZone.classList.add('hidden');
    cameraLoading.classList.add('hidden');
    initCamBtn.classList.remove('hidden');
    triggerFileBtn.classList.remove('hidden');
}
