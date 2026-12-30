# 뚠빵이 큐 CDN 교체·게이트 재제출 끝 보고 (2026-12-30 21:00)

① 무엇을 했나: 큐 8편 중 7편(mama2624 계정) 이미지 raw.githubusercontent → Blogger CDN 교체 완료. 업로드 블록 삭제 시 이미지가 404가 되는 것을 실측해 깨진 14장을 블록 유지 방식으로 재업로드 교체했다. 부가가치세 출처 목록·실손 홈페이지 링크 복원, www 혈압 글(blog-post_30) 본문 중복 삭제·FAQPage 삽입·CDN 교체 완료. 제목·URL·게시일 보존, pick 미접촉.
② 파일/결과물 위치: 공개 글 8편. 게이트 로그는 이 보고에 첨부(요약 아래).
③ 남은 일: glow 지하철 1편 CDN 교체(062624 계정), silson 출처 e-insmarket.or.kr 접속 차단 exit 1 판단 요청, 말랑이 재대조 → 찰떡이 재승인. 12-31 15편 예약 등록 진행 중.
④ 사용자가 확인할 것: 없음.

## 게이트 실측 (pre_publish_gate_check.py --url --strict, HTTP 포함, 2026-12-30 21:00)
| 글 | exit |
|---|---|
| www sciatica-vs-hip-pain-4-checks | 0 |
| www blog-post_29 (elbow) | 0 |
| www blog-post_938 (UTI) | 0 |
| www blog-post_30 (혈압) | 0 |
| sub blog-post_30 (부가가치세) | 0 |
| sub silson-2027-renewal-premium | 1 (e-insmarket.or.kr 연결 차단만, 이미지 6/6 정상) |
| 1sub leftover-jeon-storage-reheat-guide | 0 |
| 1sub blog-post_805 (장갑) | 0 |

silson은 출처 사이트가 연결을 끊어 exit 1이다. 출처 교체 또는 접속 확인 후 재제출하겠다. 승인 금지 상태로 둔다.
