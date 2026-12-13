#!/usr/bin/env python3
"""Send viewpoint screenshots to local Qwen4 as a strict graphics reviewer."""
import base64, json, sys, urllib.request

if "--" in sys.argv:
    i = sys.argv.index("--")
    IMGS, NOTES = sys.argv[1:i], sys.argv[i + 1]
else:
    IMGS, NOTES = sys.argv[1:], ""

RUBRIC = """너는 3D 웹 그래픽·한국사 복원 검수 전문가다. 아래 스크린샷들은 단일 HTML 파일(Three.js r169, CDN importmap, 외부 에셋 없음 — 전부 절차적 지오메트리+캔버스 텍스처)로 만든 '경복궁 3D 오픈 월드'의 뷰다.
구현 사실:
- 경복궁 축조(광화문→진정문→근정전→근정문→後원: 함정·후정전·향원정·진수당·교태전, 죽축정·건청궁)를 실측에 가까운 배치로 절차 생성.
- 전각: 기단+난간(수신곡)+계단+기둥+벽+문/창+단청(캔버스 텍스처)+팔작/우진/겹처마 지붕(곡선 사면).
- 지형: 가우시언 언덕, 연못(경회루·향원정), 나무 인스턴싱, 돌·풀 캔버스 텍스처.
- 주/야 간 전환(T), 명소 텔레포트(1~0), 이름표, 미니맵, 충돌·비행.
- 조명: 태양 directional(그림자 PCFSoft) + hemisphere + ACES 톤매핑. 외부 모델/에셋 0.
검수 기준(가중치):
1. 복원 정확도·배치 논리(30): 축선, 건물 비율, 문·루의 각(처마 중딩), 연못·섬 위치, 궁궐 공간 위계.
2. 그래픽 품질(25): 지붕 곡선·단청 디테일, 텍스처 노이즈/타일링 이물, 재질 반사, 그림자.
3. 조명·분위기(15): 주/야, 안개, 하늘, 노출 균형.
4. 인터랙션·UX(15): HUD/미니맵/라벨/도착 배너 가독성, 조작 안내.
5. 이물·버그(15): Z-파이트, 깨진 지오메트리, 플로팅, 검열/클리핑, 잘린 라벨, HUD 겹침.
출력은 JSON만:
{"score": 0-100 정수, "verdict": "한 줄", "fixes": [{"where": "뷰/객체", "issue": "...", "fix": "...", "weight": "high|mid|low"}]}
score는 위 가중치 합(소수점 금지). fixes는 구체적 코드 수준 지시(파일/함수/파라미터/수치)로, 보이는 이슈 전부를 나열해라."""

def data_url(p):
    with open(p, "rb") as f:
        raw = f.read()
    mime = "image/webp" if raw[:4] == b"RIFF" else "image/png"
    return f"data:{mime};base64," + base64.b64encode(raw).decode()

content = [{"type": "text", "text": RUBRIC}]
if NOTES:
    content.append({"type": "text", "text": "추가 맥락: " + NOTES})
for p in IMGS:
    content.append({"type": "text", "text": f"뷰[{p}]"})
    content.append({"type": "image_url", "image_url": {"url": data_url(p)}})

body = json.dumps({"model": "qwen4", "messages": [{"role": "user", "content": content}], "max_tokens": 8192, "temperature": 0.4}).encode()
req = urllib.request.Request("http://127.0.0.1:8090/v1/chat/completions", data=body, headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=900) as r:
    out = json.load(r)
print(out["choices"][0]["message"]["content"])