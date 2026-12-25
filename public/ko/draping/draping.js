// ============================================================
// 가상 컬러 드레이핑 (Virtual Color Draping)
// 1) 사진 준비 (웹캠/업로드) → 2) 얼굴 위치 보정(드래그/리사이즈) →
// 3) 캔버스에 사진 + "천을 두른" 듯한 컬러 드레이프를 합성해서 보여줌
// ============================================================

// 12타입 컬러 데이터 (precision.js와 동일한 팔레트/설명 재사용)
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

// ---------- 상태 ----------
let localStream = null;
let capturedDataURL = null;
let naturalW = 0, naturalH = 0;
let calib = { cx: 0.5, cy: 0.42, r: 0.22 }; // 자연 이미지 대비 비율(0~1)로 저장
let mode = 'single'; // 'single' | 'compare'
let immersiveMode = false;
let slotA = { type: null, color: null };
let slotB = { type: null, color: null };

// ---------- DOM refs: Step 1 (촬영) ----------
const step1 = document.getElementById('d-step1');
const step2 = document.getElementById('d-step2');
const step3 = document.getElementById('d-step3');

const initCamBtn = document.getElementById('d-init-cam-btn');
const cameraZone = document.getElementById('d-camera-zone');
const cameraLoading = document.getElementById('d-camera-loading');
const webcam = document.getElementById('d-webcam');
const captureBtn = document.getElementById('d-capture-btn');
const sourceCanvas = document.getElementById('d-source-canvas');
const triggerFileBtn = document.getElementById('d-trigger-file-btn');
const imageFileInput = document.getElementById('d-image-file-input');

// ---------- DOM refs: Step 2 (보정) ----------
const calibStage = document.getElementById('d-calib-stage');
const calibImg = document.getElementById('d-calib-img');
const calibCircle = document.getElementById('d-calib-circle');
const calibHandle = document.getElementById('d-calib-handle');
const calibRetakeBtn = document.getElementById('d-calib-retake-btn');
const calibConfirmBtn = document.getElementById('d-calib-confirm-btn');

// ---------- DOM refs: Step 3 (드레이핑) ----------
const drapeCanvas = document.getElementById('d-drape-canvas');
const modeSingleBtn = document.getElementById('d-mode-single');
const modeCompareBtn = document.getElementById('d-mode-compare');
const modeImmersiveBtn = document.getElementById('d-mode-immersive');
const slotALabel = document.getElementById('d-slot-a-label');
const typeGridA = document.getElementById('d-type-grid-a');
const swatchRowA = document.getElementById('d-swatch-row-a');
const slotBZone = document.getElementById('d-slot-b-zone');
const typeGridB = document.getElementById('d-type-grid-b');
const swatchRowB = document.getElementById('d-swatch-row-b');
const commentary = document.getElementById('d-commentary');
const redoBtn = document.getElementById('d-redo-btn');
const downloadBtn = document.getElementById('d-download-btn');

// ============================================================
// Step 1: 사진 준비 (기존 AI 분석 섹션과 동일한 웹캠/업로드 패턴)
// ============================================================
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
        alert('카메라를 사용할 수 없어요. 대신 사진을 업로드해주세요.');
        console.error(err);
    }
});

captureBtn.addEventListener('click', () => {
    if (!localStream) return;
    cameraZone.classList.add('hidden');
    cameraLoading.classList.remove('hidden');

    const ctx = sourceCanvas.getContext('2d');
    const w = webcam.videoWidth || 640;
    const h = webcam.videoHeight || 480;
    sourceCanvas.width = w;
    sourceCanvas.height = h;

    ctx.translate(w, 0);
    ctx.scale(-1, 1);
    ctx.drawImage(webcam, 0, 0, w, h);

    finishCapture(w, h);
});

triggerFileBtn.addEventListener('click', () => imageFileInput.click());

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
        const ctx = sourceCanvas.getContext('2d');
        const maxDim = 900;
        let w = img.width, h = img.height;
        if (w > maxDim || h > maxDim) {
            if (w > h) { h = Math.round((maxDim / w) * h); w = maxDim; }
            else { w = Math.round((maxDim / h) * w); h = maxDim; }
        }
        sourceCanvas.width = w;
        sourceCanvas.height = h;
        ctx.drawImage(img, 0, 0, w, h);

        finishCapture(w, h);
        URL.revokeObjectURL(img.src);
        imageFileInput.value = "";
    };
});

function finishCapture(w, h) {
    naturalW = w;
    naturalH = h;
    capturedDataURL = sourceCanvas.toDataURL('image/jpeg', 0.92);

    setTimeout(() => {
        cameraLoading.classList.add('hidden');
        initCamBtn.classList.remove('hidden');
        triggerFileBtn.classList.remove('hidden');
        stopCamera();
        goToStep2();
    }, 400);
}

function stopCamera() {
    if (localStream) {
        localStream.getTracks().forEach(track => track.stop());
        localStream = null;
    }
    webcam.srcObject = null;
    cameraZone.classList.add('hidden');
    cameraLoading.classList.add('hidden');
}

// ============================================================
// Step 2: 얼굴 위치 보정 (드래그로 이동, 핸들로 크기 조절)
// ============================================================
function goToStep2() {
    step1.classList.add('hidden');
    step3.classList.add('hidden');
    step2.classList.remove('hidden');
    calibImg.src = capturedDataURL;
    calibImg.onload = () => {
        // 기본 위치: 스테이지 중앙 상단쯤에 원을 놓는다
        placeCalibCircleFromRatio();
    };
    step2.scrollIntoView({ behavior: 'smooth' });
}

function placeCalibCircleFromRatio() {
    const stageW = calibStage.clientWidth;
    const stageH = calibImg.clientHeight || (stageW * naturalH / naturalW);
    const r = calib.r * stageW;
    const cx = calib.cx * stageW;
    const cy = calib.cy * stageH;
    calibCircle.style.width = (r * 2) + 'px';
    calibCircle.style.height = (r * 2) + 'px';
    calibCircle.style.left = (cx - r) + 'px';
    calibCircle.style.top = (cy - r) + 'px';
}

let dragMode = null; // 'move' | 'resize'
let dragStart = null;

calibCircle.addEventListener('pointerdown', (e) => {
    if (e.target === calibHandle) return;
    dragMode = 'move';
    dragStart = { x: e.clientX, y: e.clientY, left: calibCircle.offsetLeft, top: calibCircle.offsetTop };
    calibCircle.setPointerCapture(e.pointerId);
});

calibHandle.addEventListener('pointerdown', (e) => {
    e.stopPropagation();
    dragMode = 'resize';
    dragStart = { x: e.clientX, y: e.clientY, size: calibCircle.offsetWidth };
    calibHandle.setPointerCapture(e.pointerId);
});

calibCircle.addEventListener('pointermove', (e) => {
    if (dragMode !== 'move' || !dragStart) return;
    const dx = e.clientX - dragStart.x;
    const dy = e.clientY - dragStart.y;
    calibCircle.style.left = (dragStart.left + dx) + 'px';
    calibCircle.style.top = (dragStart.top + dy) + 'px';
});

calibHandle.addEventListener('pointermove', (e) => {
    if (dragMode !== 'resize' || !dragStart) return;
    const dx = e.clientX - dragStart.x;
    const newSize = Math.max(40, dragStart.size + dx);
    calibCircle.style.width = newSize + 'px';
    calibCircle.style.height = newSize + 'px';
});

function endDrag(e) {
    dragMode = null;
    dragStart = null;
}
calibCircle.addEventListener('pointerup', endDrag);
calibCircle.addEventListener('pointercancel', endDrag);
calibHandle.addEventListener('pointerup', endDrag);
calibHandle.addEventListener('pointercancel', endDrag);

calibRetakeBtn.addEventListener('click', () => {
    step2.classList.add('hidden');
    step1.classList.remove('hidden');
    step1.scrollIntoView({ behavior: 'smooth' });
});

calibConfirmBtn.addEventListener('click', () => {
    // 화면상의 원 위치/크기를 자연 이미지 비율로 저장
    const stageW = calibStage.clientWidth;
    const stageH = calibImg.clientHeight;
    const r = calibCircle.offsetWidth / 2;
    const cx = calibCircle.offsetLeft + r;
    const cy = calibCircle.offsetTop + r;

    calib = {
        cx: cx / stageW,
        cy: cy / stageH,
        r: r / stageW
    };

    calibConfirmBtn.disabled = true;
    calibConfirmBtn.innerText = '사진 다듬는 중...';

    cropToBustFrame().then(() => {
        calibConfirmBtn.disabled = false;
        calibConfirmBtn.innerText = '위치 확정하고 시작하기';
        goToStep3();
    });
});

// 얼굴이 항상 프레임의 일정 비율을 차지하도록 자동으로 확대/크롭한다.
// (원본 사진이 상반신 전체를 담고 있든 얼굴 클로즈업이든, 크롭 후에는
//  얼굴 지름이 항상 프레임 가로폭의 약 15%가 되도록 통일 -> 드레이프 천이
//  매번 일관되고 충분히 크게 보이게 됨)
function cropToBustFrame() {
    return new Promise((resolve) => {
        const img = new Image();
        img.onload = () => {
            const r = calib.r; // 원본 이미지 가로폭 대비 얼굴 반지름 비율

            let cropW = Math.min(1, r * 6.5);
            let cropLeft = calib.cx - cropW / 2;
            cropLeft = Math.max(0, Math.min(1 - cropW, cropLeft));

            const topFrac = Math.max(0, calib.cy - r * 2.0);
            const bottomFrac = Math.min(1, calib.cy + r * 3.8);

            const cropLeftPx = cropLeft * naturalW;
            const cropWPx = cropW * naturalW;
            const cropTopPx = topFrac * naturalH;
            const cropHPx = (bottomFrac - topFrac) * naturalH;

            if (cropWPx < 10 || cropHPx < 10) { resolve(); return; }

            const outCanvas = document.createElement('canvas');
            outCanvas.width = Math.round(cropWPx);
            outCanvas.height = Math.round(cropHPx);
            const octx = outCanvas.getContext('2d');
            octx.drawImage(img, cropLeftPx, cropTopPx, cropWPx, cropHPx, 0, 0, outCanvas.width, outCanvas.height);

            capturedDataURL = outCanvas.toDataURL('image/jpeg', 0.92);
            naturalW = outCanvas.width;
            naturalH = outCanvas.height;

            calib = {
                cx: (calib.cx - cropLeft) / cropW,
                cy: (calib.cy - topFrac) / (bottomFrac - topFrac),
                r: r / cropW
            };
            resolve();
        };
        img.onerror = () => resolve();
        img.src = capturedDataURL;
    });
}

// ============================================================
// Step 3: 드레이핑 체험
// ============================================================
function goToStep3() {
    step2.classList.add('hidden');
    step3.classList.remove('hidden');
    step3.scrollIntoView({ behavior: 'smooth' });

    if (!slotA.type) {
        setSlot('a', 'trueSpring', 0);
    } else {
        renderDrape();
    }
}

redoBtn.addEventListener('click', () => {
    step3.classList.add('hidden');
    step2.classList.remove('hidden');
    calibImg.src = capturedDataURL;
    placeCalibCircleFromRatio();
    step2.scrollIntoView({ behavior: 'smooth' });
});

modeSingleBtn.addEventListener('click', () => {
    mode = 'single';
    modeSingleBtn.classList.add('active');
    modeCompareBtn.classList.remove('active');
    slotBZone.classList.add('hidden');
    slotALabel.innerText = '타입 고르기';
    renderDrape();
});

modeCompareBtn.addEventListener('click', () => {
    mode = 'compare';
    modeCompareBtn.classList.add('active');
    modeSingleBtn.classList.remove('active');
    slotBZone.classList.remove('hidden');
    slotALabel.innerText = '왼쪽 컬러 (A)';
    if (!slotB.type) setSlot('b', 'trueWinter', 0);
    else renderDrape();
});

modeImmersiveBtn.addEventListener('click', () => {
    immersiveMode = !immersiveMode;
    modeImmersiveBtn.classList.toggle('active', immersiveMode);
    renderDrape();
});

typeGridA.addEventListener('click', (e) => {
    const btn = e.target.closest('.t');
    if (!btn) return;
    setSlot('a', btn.dataset.type, 0);
});

typeGridB.addEventListener('click', (e) => {
    const btn = e.target.closest('.t');
    if (!btn) return;
    setSlot('b', btn.dataset.type, 0);
});

function setSlot(slot, typeKey, colorIndex) {
    const data = results[typeKey];
    if (!data) return;
    const color = data.colors[colorIndex];

    if (slot === 'a') {
        slotA = { type: typeKey, color: color };
        highlightGrid(typeGridA, typeKey, 'active');
        renderSwatches(swatchRowA, typeKey, colorIndex, 'a');
    } else {
        slotB = { type: typeKey, color: color };
        highlightGrid(typeGridB, typeKey, 'active-b');
        renderSwatches(swatchRowB, typeKey, colorIndex, 'b');
    }
    updateCommentary();
    renderDrape();
}

function highlightGrid(grid, typeKey, activeClass) {
    grid.querySelectorAll('.t').forEach(b => {
        b.classList.remove('active', 'active-b');
        if (b.dataset.type === typeKey) b.classList.add(activeClass);
    });
}

function renderSwatches(row, typeKey, activeIndex, slot) {
    const data = results[typeKey];
    row.innerHTML = "";
    data.colors.forEach((clr, idx) => {
        const dot = document.createElement('div');
        dot.className = 'swatch' + (idx === activeIndex ? (slot === 'a' ? ' active' : ' active-b') : '');
        dot.style.backgroundColor = clr;
        dot.addEventListener('click', () => {
            if (slot === 'a') {
                slotA = { type: typeKey, color: clr };
                renderSwatches(swatchRowA, typeKey, idx, 'a');
            } else {
                slotB = { type: typeKey, color: clr };
                renderSwatches(swatchRowB, typeKey, idx, 'b');
            }
            updateCommentary();
            renderDrape();
        });
        row.appendChild(dot);
    });
}

function updateCommentary() {
    if (mode === 'single') {
        const d = results[slotA.type];
        commentary.innerHTML = `<strong>${d.title}</strong> — ${d.desc}`;
    } else {
        const da = results[slotA.type];
        const db = results[slotB.type];
        commentary.innerHTML = `왼쪽 <strong>${da.title}</strong> vs 오른쪽 <strong>${db.title}</strong> — 어느 쪽이 얼굴을 더 화사하게 살려주는지 비교해보세요.`;
    }
}

// ---------- 캔버스 렌더링 (사진 + 드레이프 합성) ----------
function renderDrape() {
    if (!capturedDataURL) return;
    const img = new Image();
    img.onload = () => {
        const maxW = 720;
        const scale = Math.min(1, maxW / naturalW);
        const cw = Math.round(naturalW * scale);
        const ch = Math.round(naturalH * scale);
        drapeCanvas.width = cw;
        drapeCanvas.height = ch;

        const ctx = drapeCanvas.getContext('2d');
        ctx.clearRect(0, 0, cw, ch);
        ctx.drawImage(img, 0, 0, cw, ch);

        const cx = calib.cx * cw;
        const cy = calib.cy * ch;
        const r = calib.r * cw;

        const colorLeft = slotA.color || '#cccccc';
        const colorRight = mode === 'single' ? (slotA.color || '#cccccc') : (slotB.color || '#cccccc');

        if (immersiveMode) {
            drawImmersiveWash(ctx, cx, cy, r, cw, ch, colorLeft, colorRight);
        }

        drawHalfDrape(ctx, cx, cy, r, cw, ch, colorLeft, 'left');
        drawHalfDrape(ctx, cx, cy, r, cw, ch, colorRight, 'right');
    };
    img.src = capturedDataURL;
}

// 얼굴 주변 전체를 은은하게 물들이는 배경 워시 (몰입 모드).
// 얼굴 바로 위는 투명하게 비워서 피부톤은 그대로 보이게 하고,
// 바깥으로 갈수록 점점 진해지는 방사형 그라데이션으로 "공간 전체가
// 그 컬러 분위기에 잠긴" 느낌을 준다. 좌/우를 다른 색으로 비교할 수 있도록
// 캔버스를 반으로 나눠 클리핑해서 그린다.
function drawImmersiveWash(ctx, cx, cy, r, canvasW, canvasH, colorLeft, colorRight) {
    const maxR = Math.sqrt(canvasW * canvasW + canvasH * canvasH) / 2;

    ctx.save();
    ctx.beginPath();
    ctx.rect(0, 0, cx, canvasH);
    ctx.clip();
    let grad = ctx.createRadialGradient(cx, cy, r * 1.3, cx, cy, maxR);
    grad.addColorStop(0, hexToRgba(colorLeft, 0));
    grad.addColorStop(1, hexToRgba(colorLeft, 0.55));
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, canvasW, canvasH);
    ctx.restore();

    ctx.save();
    ctx.beginPath();
    ctx.rect(cx, 0, canvasW - cx, canvasH);
    ctx.clip();
    grad = ctx.createRadialGradient(cx, cy, r * 1.3, cx, cy, maxR);
    grad.addColorStop(0, hexToRgba(colorRight, 0));
    grad.addColorStop(1, hexToRgba(colorRight, 0.55));
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, canvasW, canvasH);
    ctx.restore();
}

function hexToRgba(hex, alpha) {
    const r = parseInt(hex.slice(1, 3), 16);
    const g = parseInt(hex.slice(3, 5), 16);
    const b = parseInt(hex.slice(5, 7), 16);
    return `rgba(${r}, ${g}, ${b}, ${alpha})`;
}

function drawHalfDrape(ctx, cx, cy, r, canvasW, canvasH, color, side) {
    const sign = side === 'left' ? -1 : 1;

    const chinX = cx + sign * r * 0.18;
    const chinY = cy + r * 0.82;
    const shoulderX = cx + sign * r * 2.6;
    const shoulderY = cy + r * 2.85;
    const bottomOuterX = cx + sign * r * 3.0;
    const bottomInnerX = cx + sign * r * 0.05;

    ctx.save();

    // 은은한 그림자 (천이 목 아래로 떨어지는 느낌)
    ctx.shadowColor = 'rgba(0,0,0,0.28)';
    ctx.shadowBlur = Math.max(6, r * 0.25);
    ctx.shadowOffsetY = r * 0.08;

    ctx.beginPath();
    ctx.moveTo(chinX, chinY);
    ctx.bezierCurveTo(
        cx + sign * r * 1.1, cy + r * 1.1,
        cx + sign * r * 2.1, cy + r * 2.05,
        shoulderX, shoulderY
    );
    ctx.lineTo(bottomOuterX, canvasH);
    ctx.lineTo(bottomInnerX, canvasH);
    ctx.bezierCurveTo(
        cx + sign * r * 0.3, cy + r * 2.7,
        cx + sign * r * 0.15, cy + r * 1.5,
        chinX, chinY
    );
    ctx.closePath();

    // 천 느낌의 그라데이션 (위쪽은 밝게, 아래쪽은 살짝 어둡게)
    const grad = ctx.createLinearGradient(cx, cy, cx, canvasH);
    grad.addColorStop(0, shadeColor(color, 18));
    grad.addColorStop(0.55, color);
    grad.addColorStop(1, shadeColor(color, -14));
    ctx.fillStyle = grad;
    ctx.fill();

    ctx.restore();

    // 목선 쪽 하이라이트 (빛이 살짝 걸리는 느낌)
    ctx.save();
    ctx.globalAlpha = 0.35;
    ctx.strokeStyle = shadeColor(color, 35);
    ctx.lineWidth = Math.max(1, r * 0.05);
    ctx.beginPath();
    ctx.moveTo(chinX, chinY);
    ctx.bezierCurveTo(
        cx + sign * r * 1.1, cy + r * 1.1,
        cx + sign * r * 2.1, cy + r * 2.05,
        shoulderX, shoulderY
    );
    ctx.stroke();
    ctx.restore();
}

// hex 컬러를 percent만큼 밝게(양수) 또는 어둡게(음수) 조정
function shadeColor(hex, percent) {
    let r = parseInt(hex.slice(1, 3), 16);
    let g = parseInt(hex.slice(3, 5), 16);
    let b = parseInt(hex.slice(5, 7), 16);

    r = Math.min(255, Math.max(0, Math.round(r + (percent / 100) * 255)));
    g = Math.min(255, Math.max(0, Math.round(g + (percent / 100) * 255)));
    b = Math.min(255, Math.max(0, Math.round(b + (percent / 100) * 255)));

    return `rgb(${r}, ${g}, ${b})`;
}

// ---------- 결과 저장 ----------
downloadBtn.addEventListener('click', () => {
    const link = document.createElement('a');
    const typeLabel = mode === 'single' ? results[slotA.type].title : `${results[slotA.type].title}_vs_${results[slotB.type].title}`;
    link.download = `personal-color-draping-${typeLabel}.png`;
    link.href = drapeCanvas.toDataURL('image/png');
    link.click();
});
