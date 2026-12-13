# 경복궁 3D 오픈 월드

단일 HTML 파일(`index.html`)로 동작하는 경복궁 절차적 3D 탐구 월드.
Three.js r169(CDN importmap) 외 에셋·모델·텍스트처 전부 0 — 지오메트리와 캔버스 텍스처만 사용.

## 실행

`index.html` 을 브라우저로 열면 된다(로컬 파일, 서버 불필요).
WASD 이동 · Shift 달리기 · F 비행 · Space/C 상하 · T 낮/밤 · L 이름표 · M 이동목록 · 1~0 명소 순간이동.

## 구성

| 경로 | 내용 |
|---|---|
| `index.html` | 빌드 산출물. 이 파일 하나로 배포된다. |
| `parts/p1.html` | 부트스트랩·렌더러·텍스처·재료(캔버스 텍스처 포함) |
| `parts/p2.html` | 지오메트리 빌더(지붕·전각·문·난간·계단) |
| `parts/p3a.html` | 궁궐 배치(광화문~후원, 명소 위치) |
| `parts/p3b.html` | 연못·경회루·섬·식생 인스턴싱 |
| `parts/p3c.html` | 나무·숲·잔디 인스턴싱 |
| `parts/p4a.html` | HUD·미니맵·라벨·도착 배너 |
| `parts/p4b.html` | 주/야 조명 전환·루프 |
| `parts/build.sh` | parts 를 이어 붙여 `index.html` 생성 |
| `review/` | 로컬 Qwen4 스크린샷 검수 스크립트(`review.py`) |
| `shots/` | 참고용 뷰 스크린샷(근정전·후정전·경회루·야간) |

## 빌드

```sh
parts/build.sh
```

parts 수정 후 반드시 재빌드해야 `index.html` 에 반영된다.

## 검수 루프

`review/review.py` 는 뷰 스크린샷을 로컬 Qwen4(`127.0.0.1:8090`)에 보내 복원 정확도·그래픽·조명·UX·이물
가중치로 0~100 점과 코드 수준 수정 지시를 JSON 으로 돌려준다.

```sh
python3 review/review.py shot1.webp shot2.webp -- "추가 맥락"
```

## 구현 메모

- 지붕: `hipRoof()` 사면 버퍼(곡선 지수 `curve`, 모서리 치켜올림 `up`) + 정미·종노.
- 단청: `danTex` 캔버스(운권·연화 문양), 기단·석재: `stoneTex`, 포장은 `paveTex`/`pathTex`.
- 물: `M.water` ShaderMaterial(fbm 노말 + 프렌넬 + 스페큘러).
- 나무: 인스턴싱(`mergeCones` 는 비인덱스 지오메트리도 병합).
- 주/야: `applyTime()` 한 곳에서 하늘·안개·등광·노출 일괄 전환.