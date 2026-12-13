<div align="center">

# 경복궁 3D 오픈 월드

**브라우저 한 창에서 거니는 절차적 경복궁 — 모델·텍스처·에셋 파일 0개**

[![Demo](https://img.shields.io/badge/라이브_데모-github.io-4c8bf5?style=for-the-badge)](https://yoobinkim541.github.io/gyeongbokgung-3d/)
![Three.js](https://img.shields.io/badge/Three.js-r169-000000?style=for-the-badge&logo=threedotjs&logoColor=white)
![Single HTML](https://img.shields.io/badge/단일_HTML-91_KiB-2ea44f?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-orange?style=for-the-badge)

<img src="shots/geunjeongjeon-day.webp" alt="근정전 주 뷰" width="920">

</div>

광화문에서 들어가 근정전 마당·후원·경회루 연못까지 — 경복궁 축선을 실측에 가까운 배치로
세우고, 지붕 곡선과 단청, 물과 나무까지 전부 **코드로 그린** 3D 탐구 월드입니다.
외부 GLTF·HDR·이미지 없이 지오메트리 버퍼와 캔버스 텍스처만으로 만들어
`index.html` 한 장이 곧 완제품입니다.

## 라이브 데모

<https://yoobinkim541.github.io/gyeongbokgung-3d/>

혹은 `index.html` 을 브라우저로 그냥 열면 됩니다. 서버·빌드 도구·설치 단계가 없습니다.

## 스크린샷

| | |
|---|---|
| <img src="shots/hujeongjeon.webp" alt="후정전" width="440"> | <img src="shots/gyeonghoeru.webp" alt="경회루" width="440"> |
| 후정전 — 단청과 겹처마 곡선 | 경회루 — 석기단 위 2층 누각과 연못 |
| <img src="shots/hyangwonjeong.webp" alt="향원정" width="440"> | <img src="shots/geunjeongjeon-night.webp" alt="근정전 야경" width="440"> |
| 향원정 — 연못 위 정자와 갈대 | 근정전 야간 — 등롱과 달빛 전환 |

## 조작

| 키 | 동작 |
|---|---|
| `W A S D` / `Shift` | 이동 / 달리기 |
| `F` | 비행 전환 |
| `Space` / `C` | 상승 / 하강 |
| `T` | 낮 ↔ 밤 전환 |
| `L` | 건물 이름표 토글 |
| `M` | 이동 목록 |
| `1` ~ `0` | 명소 순간이동 (광화문·근정전·후정전·경회루…) |
| `Esc` | 커서 해제 |

## 특징

- **절차적 지오메트리** — 팔작·우진각·겹처마 지붕은 사면 버퍼에 곡선 지수와 모서리 치켜올림을
  넣어 정점마다 처마 처짐을 계산합니다. 전각은 기단·난간(수신곡)·계단·기둥·격문·단청까지
  파라미터 하나로 생성.
- **캔버스 텍스처** — 단청(운권·연화 문양), 석재, 황토 벽, 기와, 판교, 풀밭, 물의 fbm 노말까지
  전부 런타임 캔버스 드로잉. 시드 RNG 로 타일 이물만 억제.
- **물 ShaderMaterial** — fbm 노말 + 프렌넬 반사 + 태양 스페큘러 3중 겹. 경회루·향원정 연못과
  물빛이 시간대(주/야)마다 변합니다.
- **주/야 조명** — 태양 directional + hemisphere + ACES 톤매핑. `T` 한 번에 하늘·안개·
  등롱·별·달·노출을 일괄 전환.
- **오픈 월드 UX** — 미니맵(명소 점 + 현재 위치), 도달 배너, 이름표 스프라이트, 충돌·비행,
  10개 명소 텔레포트.

## 구조

```
경복궁-3d/
├─ index.html        # 빌드 산출물 — 이 한 장으로 배포
├─ parts/            # 소스 7조각 (이어 붙이면 index.html)
│  ├─ p1.html        # 부트스트랩·렌더러·캔버스 텍스처·재료
│  ├─ p2.html        # 지오메트리 빌더 (지붕·전각·문·난간·계단)
│  ├─ p3a.html       # 궁궐 배치·명소 좌표
│  ├─ p3b.html       # 연못·경회루·섬
│  ├─ p3c.html       # 나무·숲·잔디 인스턴싱
│  ├─ p4a.html       # HUD·미니맵·라벨·배너
│  ├─ p4b.html       # 주/야 조명·렌더 루프
│  └─ build.sh       # parts → index.html
├─ review/
│  └─ review.py      # 로컬 Qwen4 스크린샷 검수 (0~100점 + 수정 지시)
├─ shots/            # 참고 뷰 스크린샷
└─ README.md
```

## 빌드

```sh
parts/build.sh
```

`parts/`를 순서대로 이어 붙여 `index.html`을 다시 굽습니다. 소스를 고친 뒤에는 반드시 실행할 것.

## 검수 루프

`review/review.py` 가 뷰 스크린샷을 로컬 LLM(Qwen4, `127.0.0.1:8090`)에 보내
복원 정확도 30 · 그래픽 25 · 조명 15 · UX 15 · 이물 15 가중치로 채점하고
파일·함수·파라미터 단위 수정 지시를 JSON으로 돌려줍니다. 95점이 나올 때까지
«슛 → 검수 → 패치 → 재빌드»를 돌렸습니다.

```sh
python3 review/review.py shot-a.webp shot-b.webp -- "추가 맥락"
```

## 한계

- 절차적 재현이라 단청 문양·석재 눈금은 의도한 모티프의 절차적 근사이고, 실물 사진과 1:1 대조는 하지 않음.
- 모바일 터치 조종 미지원 (키보드 전용). Three.js CDN importmap 사용 — 오프라인에서는 Three.js만 캐시 필요.

## 라이선스

MIT — [LICENSE](LICENSE)