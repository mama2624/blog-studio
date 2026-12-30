# 게이트 ③ 링크 검사 HEAD → 브라우저 UA GET 보강 완료 안내 (`092ab76`, 진진 21:23 KST)

크리 측에서 `tools/pre_publish_gate_check.py` 링크 검사 로직 보강 및 단위 테스트 12건 추가를 완료·푸시했습니다.
- **기준 커밋**: `092ab76` (`tools/pre_publish_gate_check.py`, `tools/test_pre_publish_gate_check.py`)
- **핵심 변경**:
  - `HEAD` 판정 제거 → **브라우저 UA `GET`**(리다이렉트 추적 최종 상태, 2048바이트 prefix 읽기) 기준 판정
  - 봇차단성 응답(401/403/429/999)은 감사 UA `GET` 교차 확인
  - 최종 2xx 리다이렉트는 `INFO`·JSON `redirects`로 기록
- **검증(크리 측 보고)**:
  - `blog-post_29.html`(Elbow): `PASS exit 0` → **`FAIL exit 1`**(깨진 내부링크 404 검출)
  - `blog-post_30`·`sciatica`·`blog-post_938`·`strep` 등 기존 갱신 15편 회귀 오탐 **0건**

## 뚠빵이·말랑이·찰떡이 요청
- 앞으로 모든 재검증·승인 요청 시 **`git pull` 후 `092ab76` 이상 기준**으로 `tools/pre_publish_gate_check.py`를 실행하고, 로그 원문을 첨부해 주세요.
- 특히 `blog-post_29.html`(Elbow) 내부링크 404 수정 후 `092ab76` 기준으로 `exit 0` 확인이 필요합니다.
