#!/usr/bin/env bash
set -e

# ==============================================================
# Find Your Personal Color -- Pinterest 자동 발행 (GitHub Actions)
# n8n/Daytona 없이 GitHub Actions 스케줄만으로 동작 (public repo라 완전 무료)
# .github/workflows/pinterest-post.yml + scripts/pinterest-post.js + pinterest-queue.json 추가
# Run this from the ROOT of your cloned repo (global-personal-color/)
# ==============================================================

echo "1/1 워크플로우, 스크립트, 큐 파일 작성..."
mkdir -p .github/workflows scripts

cat > .github/workflows/pinterest-post.yml <<'EOF_GPC'
name: Pinterest 자동 발행

on:
  schedule:
    # UTC 01:00 = 한국시간(KST) 오전 10시, 월/수/금
    - cron: '0 1 * * 1,3,5'
  workflow_dispatch: {}   # Actions 탭에서 수동 실행 버튼도 사용 가능

permissions:
  contents: write

jobs:
  post-pin:
    runs-on: ubuntu-latest
    steps:
      - name: 저장소 체크아웃
        uses: actions/checkout@v4

      - name: Node.js 설정
        uses: actions/setup-node@v4
        with:
          node-version: '20'

      - name: 핀 발행 스크립트 실행
        id: post
        env:
          PINTEREST_APP_ID: ${{ secrets.PINTEREST_APP_ID }}
          PINTEREST_APP_SECRET: ${{ secrets.PINTEREST_APP_SECRET }}
          PINTEREST_REFRESH_TOKEN: ${{ secrets.PINTEREST_REFRESH_TOKEN }}
        run: node scripts/pinterest-post.js

      - name: 큐 파일 변경사항 커밋
        run: |
          git config user.name "pinterest-bot"
          git config user.email "actions@github.com"
          git add pinterest-queue.json
          git diff --staged --quiet || git commit -m "chore: mark pin as posted [skip ci]"
          git push

      - name: 회전된 refresh_token을 GitHub Secret에 갱신
        if: steps.post.outputs.new_refresh_token != ''
        env:
          GH_TOKEN: ${{ secrets.GH_PAT_SECRETS_WRITE }}
        run: |
          gh secret set PINTEREST_REFRESH_TOKEN \
            --body "${{ steps.post.outputs.new_refresh_token }}" \
            --repo ${{ github.repository }}
EOF_GPC

cat > scripts/pinterest-post.js <<'EOF_GPC'
// ============================================================
// Pinterest 자동 발행 스크립트
// GitHub Actions 스케줄(cron)에 의해 실행됨.
// 1) refresh_token으로 access_token 새로 발급 (Pinterest는 매번 refresh_token도 함께 회전시킴)
// 2) pinterest-queue.json에서 아직 안 올린 다음 핀을 찾아서 Create Pin API 호출
// 3) 큐 파일에 posted 표시 (워크플로우에서 커밋)
// 4) 새로 회전된 refresh_token을 GITHUB_OUTPUT으로 넘김 (워크플로우에서 Secret 갱신에 사용)
// ============================================================

const fs = require('fs');
const path = require('path');
const https = require('https');

const APP_ID = process.env.PINTEREST_APP_ID;
const APP_SECRET = process.env.PINTEREST_APP_SECRET;
const REFRESH_TOKEN = process.env.PINTEREST_REFRESH_TOKEN;
const QUEUE_PATH = path.join(__dirname, '..', 'pinterest-queue.json');

function postRequest(url, headers, bodyString) {
    return new Promise((resolve, reject) => {
        const u = new URL(url);
        const req = https.request(
            {
                hostname: u.hostname,
                path: u.pathname + u.search,
                method: 'POST',
                headers
            },
            (res) => {
                let data = '';
                res.on('data', (chunk) => (data += chunk));
                res.on('end', () => {
                    let json;
                    try {
                        json = JSON.parse(data);
                    } catch (e) {
                        json = { raw: data };
                    }
                    if (res.statusCode >= 200 && res.statusCode < 300) {
                        resolve(json);
                    } else {
                        reject(new Error(`HTTP ${res.statusCode}: ${JSON.stringify(json)}`));
                    }
                });
            }
        );
        req.on('error', reject);
        req.write(bodyString);
        req.end();
    });
}

async function refreshAccessToken() {
    const basicAuth = Buffer.from(`${APP_ID}:${APP_SECRET}`).toString('base64');
    const body = new URLSearchParams({
        grant_type: 'refresh_token',
        refresh_token: REFRESH_TOKEN
    }).toString();

    const result = await postRequest(
        'https://api.pinterest.com/v5/oauth/token',
        {
            Authorization: `Basic ${basicAuth}`,
            'Content-Type': 'application/x-www-form-urlencoded',
            'Content-Length': Buffer.byteLength(body)
        },
        body
    );

    if (!result.access_token) {
        throw new Error('토큰 갱신 실패: ' + JSON.stringify(result));
    }
    return result; // { access_token, refresh_token, expires_in, ... }
}

async function createPin(accessToken, pin) {
    const payload = {
        board_id: pin.boardId,
        title: pin.title,
        description: pin.description,
        media_source: {
            source_type: 'image_url',
            url: pin.imageUrl
        }
    };
    if (pin.link) payload.link = pin.link;

    const body = JSON.stringify(payload);

    return postRequest(
        'https://api.pinterest.com/v5/pins',
        {
            Authorization: `Bearer ${accessToken}`,
            'Content-Type': 'application/json',
            'Content-Length': Buffer.byteLength(body)
        },
        body
    );
}

async function main() {
    if (!APP_ID || !APP_SECRET || !REFRESH_TOKEN) {
        throw new Error(
            'PINTEREST_APP_ID / PINTEREST_APP_SECRET / PINTEREST_REFRESH_TOKEN 환경변수가 필요합니다. (GitHub Secrets 설정 확인)'
        );
    }

    const queue = JSON.parse(fs.readFileSync(QUEUE_PATH, 'utf8'));
    const nextPin = queue.pins.find((p) => !p.posted);

    if (!nextPin) {
        console.log('큐에 올릴 핀이 더 이상 없습니다. pinterest-queue.json에 새 핀을 추가해주세요.');
        return;
    }

    console.log('토큰 갱신 중...');
    const tokenResult = await refreshAccessToken();

    console.log(`핀 발행 중: [${nextPin.language}] ${nextPin.title}`);
    const pinResult = await createPin(tokenResult.access_token, nextPin);

    nextPin.posted = true;
    nextPin.postedAt = new Date().toISOString();
    nextPin.pinterestPinId = pinResult.id || null;

    fs.writeFileSync(QUEUE_PATH, JSON.stringify(queue, null, 2) + '\n', 'utf8');

    // 다음 실행을 위해 회전된 refresh_token을 워크플로우로 전달 (GitHub Secret 갱신용)
    const githubOutput = process.env.GITHUB_OUTPUT;
    if (githubOutput && tokenResult.refresh_token) {
        fs.appendFileSync(githubOutput, `new_refresh_token=${tokenResult.refresh_token}\n`);
    }

    console.log('완료:', nextPin.title, '-> Pinterest Pin ID:', pinResult.id);
}

main().catch((err) => {
    console.error('에러 발생:', err.message);
    process.exit(1);
});
EOF_GPC

if [ -f pinterest-queue.json ]; then
  echo "  pinterest-queue.json이 이미 존재해서 건드리지 않았습니다 (기존 큐 보존)."
else
cat > pinterest-queue.json <<'EOF_GPC'
{
  "_readme": "이 파일은 발행 대기열입니다. 스크립트가 위에서부터 순서대로 posted:false인 항목을 하나씩 찾아 발행하고 posted:true로 표시합니다. 아래 2개는 예시(placeholder)입니다 — 실제 핀 이미지 URL, 제목, 설명, boardId로 교체한 뒤 필요한 만큼 추가해주세요.",
  "pins": [
    {
      "language": "en",
      "title": "PLACEHOLDER — Spring Warm Palette",
      "description": "PLACEHOLDER — 실제 핀 설명 텍스트로 교체해주세요.",
      "imageUrl": "https://findyourpersonalcolor.com/assets/pinterest/en-spring.png",
      "boardId": "PLACEHOLDER_BOARD_ID_EN",
      "link": "https://findyourpersonalcolor.com/en/",
      "posted": false
    },
    {
      "language": "es",
      "title": "PLACEHOLDER — Paleta Cálida de Primavera",
      "description": "PLACEHOLDER — 실제 핀 설명 텍스트로 교체해주세요.",
      "imageUrl": "https://findyourpersonalcolor.com/assets/pinterest/es-spring.png",
      "boardId": "PLACEHOLDER_BOARD_ID_ES",
      "link": "https://findyourpersonalcolor.com/es/",
      "posted": false
    }
  ]
}
EOF_GPC
  echo "  pinterest-queue.json 신규 생성 (placeholder 데이터 -- 실제 핀 정보로 교체 필요)"
fi

echo "커밋 및 푸시..."
git add -A
git commit -m "Add Pinterest auto-posting via scheduled GitHub Actions workflow"
git push

echo "완료."
echo ""
echo "=== 다음으로 꼭 해야 하는 것 ==="
echo "1. GitHub 저장소 Settings > Secrets and variables > Actions 에서 아래 4개 Secret 등록:"
echo "   - PINTEREST_APP_ID"
echo "   - PINTEREST_APP_SECRET"
echo "   - PINTEREST_REFRESH_TOKEN"
echo "   - GH_PAT_SECRETS_WRITE (이 저장소 한정, Secrets 읽기/쓰기 권한의 fine-grained PAT)"
echo "2. pinterest-queue.json의 PLACEHOLDER 값들을 실제 핀 이미지 URL/제목/설명/board ID로 교체"
echo "3. Actions 탭에서 워크플로우를 한 번 수동 실행(workflow_dispatch)해서 정상 동작 확인 권장"
