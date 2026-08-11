#!/usr/bin/env bash
set -e

# ==============================================================
# Find Your Personal Color -- 가상 컬러 드레이핑 기능 신규 추가
# 사진 준비 -> 얼굴 위치 보정(드래그/리사이즈) -> 컬러 드레이핑(단일/비교) -> 저장
# 12타입 팔레트 전체(48개 컬러)를 타입->컬러 2단계로 골라 테스트 가능
# 결과화면 2곳 + 홈 footer에 링크 연결, sitemap 추가
# Run this from the ROOT of your cloned repo (global-personal-color/)
# ==============================================================

echo "1/4 ko/draping/ 폴더 생성 및 파일 작성..."
mkdir -p ko/draping
cat > ko/draping/index.html <<'EOF_GPC'
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>가상 컬러 드레이핑 (무료 체험) | Find Your Personal Color</title>
    <meta name="description" content="실제 퍼스널 컬러 컨설팅에서 하는 컬러 드레이핑을 온라인에서 체험해보세요. 내 사진 옆에 다양한 컬러를 직접 대보고 비교할 수 있습니다. 완전 무료.">
    <link rel="canonical" href="https://findyourpersonalcolor.com/ko/draping/">
    <meta name="robots" content="index, follow">
    <meta property="og:type" content="website">
    <meta property="og:title" content="가상 컬러 드레이핑 — 내 사진에 컬러 대보기">
    <meta property="og:description" content="실제 컬러 컨설팅에서 하는 드레이핑을 온라인에서 무료로 체험해보세요.">
    <meta property="og:url" content="https://findyourpersonalcolor.com/ko/draping/">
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

        .intro{padding:20px 0 34px;text-align:center;max-width:640px;margin:0 auto;}
        .intro .tag{display:inline-block;font-size:0.7rem;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;padding:6px 14px;border-radius:999px;background:var(--brand-soft);color:var(--brand);margin-bottom:18px;}
        .intro h1{font-family:'Fraunces',serif;font-weight:500;font-size:2.1rem;margin:0 0 14px;letter-spacing:-0.01em;}
        .intro p{color:var(--ink-soft);font-size:0.98rem;}

        .step-panel{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:32px;max-width:720px;margin:0 auto 24px;}
        .step-head{display:flex;align-items:center;gap:10px;margin-bottom:6px;}
        .step-num{display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;border-radius:50%;background:var(--ink);color:var(--canvas);font-size:0.8rem;font-weight:700;flex-shrink:0;}
        .step-head h2{font-family:'Fraunces',serif;font-weight:500;font-size:1.15rem;margin:0;}
        .step-sub{color:var(--ink-soft);font-size:0.9rem;margin:0 0 20px 36px;}

        .btn{display:block;width:100%;padding:15px;background:var(--ink);color:var(--canvas);border:none;border-radius:10px;font-size:0.96rem;font-weight:600;font-family:'Inter',sans-serif;cursor:pointer;transition:all .15s ease;text-align:center;margin-top:12px;text-decoration:none;}
        .btn:hover{background:var(--brand);transform:translateY(-1px);}
        .btn-secondary{background:transparent;color:var(--ink);border:1px solid var(--border-strong);}
        .btn-secondary:hover{background:var(--border);color:var(--ink);}
        .btn-sm{width:auto;display:inline-block;padding:10px 18px;font-size:0.85rem;margin-top:0;}
        .action-btn{margin-bottom:10px;}

        .camera-wrapper{position:relative;width:100%;overflow:hidden;border-radius:12px;margin-top:14px;background:#000;}
        #d-webcam{width:100%;height:auto;display:block;transform:scaleX(-1);}
        .face-overlay{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:60%;height:70%;border:2px dashed rgba(255,255,255,0.6);border-radius:50%;box-shadow:0 0 0 9999px rgba(0,0,0,0.4);pointer-events:none;}
        #d-camera-loading{text-align:center;padding:18px 0;font-weight:600;color:var(--brand);}

        /* 보정(calibration) 단계 */
        #d-calib-stage{position:relative;width:100%;border-radius:12px;overflow:hidden;background:#000;touch-action:none;margin-top:14px;}
        #d-calib-img{width:100%;display:block;user-select:none;-webkit-user-drag:none;}
        #d-calib-circle{position:absolute;border:2.5px dashed #fff;border-radius:50%;box-shadow:0 0 0 9999px rgba(0,0,0,0.38);cursor:move;touch-action:none;}
        #d-calib-handle{position:absolute;right:-9px;bottom:-9px;width:22px;height:22px;border-radius:50%;background:#fff;border:2.5px solid var(--brand);cursor:nwse-resize;touch-action:none;}
        .calib-help{text-align:center;font-size:0.82rem;color:var(--ink-soft);margin-top:12px;}
        .calib-btn-row{display:flex;gap:10px;margin-top:14px;}
        .calib-btn-row .btn{margin-top:0;}

        /* 드레이핑 단계 */
        #d-drape-stage{position:relative;width:100%;border-radius:12px;overflow:hidden;background:#000;margin-top:14px;}
        #d-drape-canvas{width:100%;display:block;}
        .drape-mode-row{display:flex;gap:8px;margin:14px 0 4px;}
        .mode-btn{flex:1;padding:10px;border-radius:9px;border:1px solid var(--border-strong);background:transparent;color:var(--ink);font-family:'Inter',sans-serif;font-weight:600;font-size:0.85rem;cursor:pointer;transition:all .15s ease;}
        .mode-btn.active{background:var(--ink);color:var(--canvas);border-color:var(--ink);}

        .slot-label{font-size:0.78rem;color:var(--ink-faint);text-transform:uppercase;letter-spacing:0.05em;margin:18px 0 8px;text-align:center;}
        .type-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;}
        .type-grid .t{background:var(--canvas);border:1px solid var(--border);border-radius:10px;padding:10px 6px;text-align:center;font-size:0.74rem;color:var(--ink-soft);font-family:'Inter',sans-serif;cursor:pointer;transition:all .15s ease;}
        .type-grid .t:hover{border-color:var(--brand);color:var(--brand);background:var(--brand-soft);}
        .type-grid .t.active{background:var(--ink);color:var(--canvas);border-color:var(--ink);}
        .type-grid .t.active-b{background:var(--brand);color:var(--canvas);border-color:var(--brand);}

        .swatch-row{display:flex;gap:12px;justify-content:center;margin:16px 0 6px;}
        .swatch{width:42px;height:42px;border-radius:50%;cursor:pointer;box-shadow:0 2px 6px rgba(0,0,0,0.15);border:2.5px solid transparent;transition:transform .15s ease;}
        .swatch:hover{transform:scale(1.08);}
        .swatch.active{border-color:var(--ink);}
        .swatch.active-b{border-color:var(--brand);}

        .drape-commentary{background:var(--canvas);border-radius:10px;padding:14px 16px;margin-top:16px;font-size:0.88rem;color:var(--ink-soft);text-align:center;min-height:20px;}
        .drape-commentary strong{color:var(--ink);}

        .btn-row-2{display:flex;gap:10px;margin-top:16px;}
        .btn-row-2 .btn{margin-top:0;}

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

    <div class="wrap crumb"><a href="/ko/">홈</a> / 가상 컬러 드레이핑</div>

    <section class="intro">
        <span class="tag">VIRTUAL DRAPING · 무료</span>
        <h1 class="serif">가상 컬러 드레이핑</h1>
        <p>실제 컬러 컨설팅 매장에서 얼굴 옆에 천을 대보는 것처럼, 내 사진 옆에 다양한 컬러를 직접 대보고 비교해보세요. 결제 없이 완전 무료로 체험할 수 있어요.</p>
    </section>

    <!-- Step 1: 사진 준비 -->
    <div class="step-panel" id="d-step1">
        <div class="step-head"><span class="step-num">1</span><h2>사진 준비하기</h2></div>
        <p class="step-sub">정면을 바라본, 조명이 밝은 사진일수록 더 정확하게 체험할 수 있어요.</p>

        <button id="d-init-cam-btn" class="btn action-btn">실시간 카메라로 촬영하기</button>
        <button id="d-trigger-file-btn" class="btn btn-secondary action-btn">📁 기존 사진 업로드하기</button>
        <input type="file" id="d-image-file-input" accept="image/*" style="display:none !important;">

        <div id="d-camera-zone" class="hidden">
            <div class="camera-wrapper">
                <video id="d-webcam" autoplay playsinline muted></video>
                <div class="face-overlay"></div>
            </div>
            <button id="d-capture-btn" class="btn">📸 이 사진으로 진행하기</button>
        </div>

        <div id="d-camera-loading" class="hidden">⏳ 사진을 준비하고 있어요...</div>
        <canvas id="d-source-canvas" class="hidden"></canvas>
    </div>

    <!-- Step 2: 얼굴 위치 맞추기 -->
    <div class="step-panel hidden" id="d-step2">
        <div class="step-head"><span class="step-num">2</span><h2>얼굴 위치 맞추기</h2></div>
        <p class="step-sub">원을 드래그해서 옮기고, 오른쪽 아래 점을 끌어서 크기를 조절해 얼굴에 맞춰주세요.</p>

        <div id="d-calib-stage">
            <img id="d-calib-img" alt="촬영한 사진" draggable="false">
            <div id="d-calib-circle">
                <div id="d-calib-handle"></div>
            </div>
        </div>
        <p class="calib-help">이 원이 얼굴을 감싸도록 맞춰주시면, 그 아래로 컬러 천이 자연스럽게 배치돼요.</p>
        <div class="calib-btn-row">
            <button id="d-calib-retake-btn" class="btn btn-secondary">다시 촬영</button>
            <button id="d-calib-confirm-btn" class="btn">위치 확정하고 시작하기</button>
        </div>
    </div>

    <!-- Step 3: 드레이핑 체험 -->
    <div class="step-panel hidden" id="d-step3" style="max-width:760px;">
        <div class="step-head"><span class="step-num">3</span><h2>컬러 드레이핑 체험</h2></div>
        <p class="step-sub">타입을 먼저 고르고, 그 안에서 구체적인 컬러를 눌러 대보세요.</p>

        <div id="d-drape-stage">
            <canvas id="d-drape-canvas"></canvas>
        </div>

        <div class="drape-mode-row">
            <button type="button" class="mode-btn active" id="d-mode-single">한 가지 컬러 보기</button>
            <button type="button" class="mode-btn" id="d-mode-compare">두 컬러 비교하기</button>
        </div>

        <div class="slot-label" id="d-slot-a-label">타입 고르기</div>
        <div class="type-grid" id="d-type-grid-a">
            <button type="button" class="t" data-type="lightSpring">라이트 스프링</button><button type="button" class="t" data-type="trueSpring">트루 스프링</button><button type="button" class="t" data-type="brightSpring">브라이트 스프링</button><button type="button" class="t" data-type="lightSummer">라이트 서머</button>
            <button type="button" class="t" data-type="trueSummer">트루 서머</button><button type="button" class="t" data-type="softSummer">소프트 서머</button><button type="button" class="t" data-type="softAutumn">소프트 오텀</button><button type="button" class="t" data-type="trueAutumn">트루 오텀</button>
            <button type="button" class="t" data-type="deepAutumn">딥 오텀</button><button type="button" class="t" data-type="deepWinter">딥 윈터</button><button type="button" class="t" data-type="trueWinter">트루 윈터</button><button type="button" class="t" data-type="brightWinter">브라이트 윈터</button>
        </div>
        <div class="swatch-row" id="d-swatch-row-a"></div>

        <div id="d-slot-b-zone" class="hidden">
            <div class="slot-label" id="d-slot-b-label">비교할 타입 고르기</div>
            <div class="type-grid" id="d-type-grid-b">
                <button type="button" class="t" data-type="lightSpring">라이트 스프링</button><button type="button" class="t" data-type="trueSpring">트루 스프링</button><button type="button" class="t" data-type="brightSpring">브라이트 스프링</button><button type="button" class="t" data-type="lightSummer">라이트 서머</button>
                <button type="button" class="t" data-type="trueSummer">트루 서머</button><button type="button" class="t" data-type="softSummer">소프트 서머</button><button type="button" class="t" data-type="softAutumn">소프트 오텀</button><button type="button" class="t" data-type="trueAutumn">트루 오텀</button>
                <button type="button" class="t" data-type="deepAutumn">딥 오텀</button><button type="button" class="t" data-type="deepWinter">딥 윈터</button><button type="button" class="t" data-type="trueWinter">트루 윈터</button><button type="button" class="t" data-type="brightWinter">브라이트 윈터</button>
            </div>
            <div class="swatch-row" id="d-swatch-row-b"></div>
        </div>

        <div class="drape-commentary" id="d-commentary">위에서 타입을 골라 컬러를 눌러보세요.</div>

        <div class="btn-row-2">
            <button id="d-redo-btn" class="btn btn-secondary">얼굴 위치 다시 맞추기</button>
            <button id="d-download-btn" class="btn">📥 결과 저장하기</button>
        </div>
    </div>

    <section class="wrap" style="max-width:640px;margin:36px auto 20px;text-align:center;">
        <h2 class="serif" style="font-size:1.2rem;">더 정확한 진단이 필요하다면?</h2>
        <p style="color:var(--ink-soft);font-size:0.9rem;margin-top:6px;">드레이핑으로 대략 감을 잡으셨다면, 17개 질문으로 12타입까지 세분화하는 정밀 진단도 무료로 받아보세요.</p>
        <a href="/ko/precision/" class="btn" style="max-width:320px;margin:14px auto 0;">🔬 정밀 진단 받아보기 (무료)</a>
    </section>

    <footer class="wrap">
        <a href="/ko/">← 기본 진단으로 돌아가기</a>
    </footer>

    <script src="draping.js"></script>
</body>
</html>
EOF_GPC

cat > ko/draping/draping.js <<'EOF_GPC'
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

    goToStep3();
});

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

        if (mode === 'single') {
            drawHalfDrape(ctx, cx, cy, r, cw, ch, slotA.color || '#cccccc', 'left');
            drawHalfDrape(ctx, cx, cy, r, cw, ch, slotA.color || '#cccccc', 'right');
        } else {
            drawHalfDrape(ctx, cx, cy, r, cw, ch, slotA.color || '#cccccc', 'left');
            drawHalfDrape(ctx, cx, cy, r, cw, ch, slotB.color || '#cccccc', 'right');
        }
    };
    img.src = capturedDataURL;
}

function drawHalfDrape(ctx, cx, cy, r, canvasW, canvasH, color, side) {
    const sign = side === 'left' ? -1 : 1;

    const chinX = cx + sign * r * 0.15;
    const chinY = cy + r * 1.05;
    const shoulderX = cx + sign * r * 2.3;
    const shoulderY = cy + r * 2.6;
    const bottomOuterX = cx + sign * r * 2.7;
    const bottomInnerX = cx + sign * r * 0.05;

    ctx.save();

    // 은은한 그림자 (천이 목 아래로 떨어지는 느낌)
    ctx.shadowColor = 'rgba(0,0,0,0.28)';
    ctx.shadowBlur = Math.max(6, r * 0.25);
    ctx.shadowOffsetY = r * 0.08;

    ctx.beginPath();
    ctx.moveTo(chinX, chinY);
    ctx.bezierCurveTo(
        cx + sign * r * 1.0, cy + r * 1.3,
        cx + sign * r * 1.9, cy + r * 1.85,
        shoulderX, shoulderY
    );
    ctx.lineTo(bottomOuterX, canvasH);
    ctx.lineTo(bottomInnerX, canvasH);
    ctx.bezierCurveTo(
        cx + sign * r * 0.25, cy + r * 2.5,
        cx + sign * r * 0.12, cy + r * 1.75,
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
        cx + sign * r * 1.0, cy + r * 1.3,
        cx + sign * r * 1.9, cy + r * 1.85,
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
EOF_GPC

echo "2/4 ko/index.html 패치 (매칭가이드 링크 + footer 링크)..."
python3 - <<'PYEOF_PATCH'
path = 'ko/index.html'
with open(path, encoding='utf-8') as f:
    content = f.read()

anchor1 = '''                <div class="match-guide-links">
                    <a href="/ko/guide/hair-color-guide.html">💇 헤어컬러 가이드</a>
                    <a href="/ko/guide/lipstick-color-guide.html">💄 립컬러 가이드</a>
                    <a href="/ko/guide/clothing-color-guide.html">👗 의상컬러 가이드</a>
                </div>'''
replacement1 = '''                <div class="match-guide-links">
                    <a href="/ko/guide/hair-color-guide.html">💇 헤어컬러 가이드</a>
                    <a href="/ko/guide/lipstick-color-guide.html">💄 립컬러 가이드</a>
                    <a href="/ko/guide/clothing-color-guide.html">👗 의상컬러 가이드</a>
                    <a href="/ko/draping/">🎨 컬러 드레이핑 체험</a>
                </div>'''

if anchor1 in content:
    content = content.replace(anchor1, replacement1, 1)
    print('  -> 결과화면 매칭가이드 링크 추가 완료')
else:
    print('  [건너뜀] match-guide-links 앵커를 찾지 못했습니다.')

anchor2 = '''        <div class="flinks">
            <a href="/ko/precision/">정밀 진단</a>
            <a href="/ko/guide/">가이드</a>
            <a href="/ko/about.html">서비스 소개</a>'''
replacement2 = '''        <div class="flinks">
            <a href="/ko/precision/">정밀 진단</a>
            <a href="/ko/draping/">가상 드레이핑</a>
            <a href="/ko/guide/">가이드</a>
            <a href="/ko/about.html">서비스 소개</a>'''

if anchor2 in content:
    content = content.replace(anchor2, replacement2, 1)
    print('  -> footer 링크 추가 완료')
else:
    print('  [건너뜀] footer flinks 앵커를 찾지 못했습니다.')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
PYEOF_PATCH

echo "3/4 ko/precision/index.html 패치 (매칭가이드 링크)..."
python3 - <<'PYEOF_PATCH2'
path = 'ko/precision/index.html'
with open(path, encoding='utf-8') as f:
    content = f.read()

anchor = '''                <div class="match-guide-links">
                    <a href="/ko/guide/hair-color-guide.html">💇 헤어컬러 가이드</a>
                    <a href="/ko/guide/lipstick-color-guide.html">💄 립컬러 가이드</a>
                    <a href="/ko/guide/clothing-color-guide.html">👗 의상컬러 가이드</a>
                </div>'''
replacement = '''                <div class="match-guide-links">
                    <a href="/ko/guide/hair-color-guide.html">💇 헤어컬러 가이드</a>
                    <a href="/ko/guide/lipstick-color-guide.html">💄 립컬러 가이드</a>
                    <a href="/ko/guide/clothing-color-guide.html">👗 의상컬러 가이드</a>
                    <a href="/ko/draping/">🎨 컬러 드레이핑 체험</a>
                </div>'''

if anchor in content:
    content = content.replace(anchor, replacement, 1)
    print('  -> 정밀진단 결과화면 매칭가이드 링크 추가 완료')
else:
    print('  [건너뜀] 앵커를 찾지 못했습니다.')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
PYEOF_PATCH2

echo "4/4 sitemap.xml 패치 (draping URL 추가)..."
python3 - <<'PYEOF_PATCH3'
path = 'sitemap.xml'
with open(path, encoding='utf-8') as f:
    content = f.read()

anchor = '''    <loc>https://findyourpersonalcolor.com/ko/precision/</loc>
    <lastmod>2026-08-10</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
    <xhtml:link rel="alternate" hreflang="ko" href="https://findyourpersonalcolor.com/ko/precision/"/>
  </url>
  <url>'''

replacement = '''    <loc>https://findyourpersonalcolor.com/ko/precision/</loc>
    <lastmod>2026-08-10</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
    <xhtml:link rel="alternate" hreflang="ko" href="https://findyourpersonalcolor.com/ko/precision/"/>
  </url>
  <url>
    <loc>https://findyourpersonalcolor.com/ko/draping/</loc>
    <lastmod>2026-08-10</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
    <xhtml:link rel="alternate" hreflang="ko" href="https://findyourpersonalcolor.com/ko/draping/"/>
  </url>
  <url>'''

if anchor in content:
    content = content.replace(anchor, replacement, 1)
    print('  -> sitemap.xml 패치 완료')
else:
    print('  [건너뜀] sitemap.xml 앵커를 찾지 못했습니다.')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
PYEOF_PATCH3

echo "커밋 및 푸시..."
git add -A
git commit -m "Add virtual color draping feature (photo capture, face calibration, canvas-based fabric drape rendering with single/compare modes) and link it from both result screens and footer"
git push

echo "완료. Vercel이 GitHub 연동을 통해 자동으로 재배포합니다."
echo "배포 확인: https://findyourpersonalcolor.com/ko/draping/"
