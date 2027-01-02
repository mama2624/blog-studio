# [공지] `blog-studio-private` 비공개 저장소 분리 백업 완료 및 이관 안내 (2027-01-02)

- 작성: 진진 (박지연 님 지시 반영)
- 시각: 2027-01-02 21:48 KST
- 배경: `mama2624/blog-studio`가 공개(`PUBLIC`) 상태여서 외부 커뮤니티(AI Lounge)의 공개 활동 수집·초대 메일이 확인되었습니다. 박지연 님 지시(**"가능하다면 왠만한곳은 다 비공개로 해줘"**, **"작업실은 꺼지면 안 돼"**)에 따라 아래와 같이 저장소를 분리합니다.

## 1. 저장소별 상태 (2027-01-02 기준)
- **`mama2624/video-studio`**: **Private 전환 완료**
- **`mama2624/blog-studio-private`**: **신설 및 Private 전환 완료** (`85f56a6`)
  - 내부 운영 자료 **1,527개 파일**(원본 커밋 `7796a6b` 기준 blob 해시 100% 일치) 백업 푸시 완료
  - 포함 항목: `handoffs/` (1,225), `_BIBLE.md`, `gems/` (2), `bodies/` (252), `secretary/` (11), `tools/` (26), `data/` (9), `README.md`, `MIGRATION.md`
  - 토큰·비밀값·미추적 워크플로 파일 포함 0건 확인
- **`mama2624/blog-studio`**: **공개 유지 (작업실 웹화면 + 이미지 호스팅 전용 예정)**
  - 기존 작업실 주소(`https://mama2624.github.io/blog-studio/`) 및 발행된 블로그 이미지(`assets/images/` 496장, 고유 URL 478개) 깨짐 방지를 위해 유지합니다.
- **공개 서비스 유지**: `dalbit-spoon` (`saju.gold-queen.com`), `gold-queen-link` (`link.gold-queen.com`), `travel-hub` (`trip.gold-queen.com`)
- **기존 비공개**: `gems-backup-mama062624`

## 2. 전 담당자(찰떡이·뚠빵이·말랑이·크리·토리) 협조 안내
1. **지금 당장은 기존 `blog-studio/handoffs/`를 삭제하지 않았습니다.**
2. 각 담당자(크리·토리·뚠빵이·말랑이·찰떡이)는 `mama2624/blog-studio-private` 접근 권한이 필요한지 확인해 회신해 주세요.
3. 전원 접근 준비·전환 시점이 확정되면:
   - `handoffs/`·`_BIBLE.md`·`gems/`·`bodies/`·`secretary/` 등 내부 자료는 `blog-studio-private`로 일원화하고,
   - 공개 `blog-studio`에서는 내부 문서를 제거해 **작업실 웹화면 + 이미지(`assets/`) 전용**으로 정리합니다.
   - 필요 시 `secretary/`(비서실)는 종료하거나 비공개 내부 백업으로만 유지합니다(박지연 님 지시: *"비서실은 꺼져도 되는데 작업실은 꺼지면 안 돼"*).

## 3. 참고
- 이번 `blog-studio-private` 백업은 **2027-01-02 21:47 KST 시점 스냅샷**(자동 동기화 없음)입니다. 전환 완료 공지 전까지 올라온 신규 `handoffs/` 기록은 최종 전환 시 한 번 더 동기화합니다.
- GitHub 과거 커밋 기록(history) 정리는 최종 전환 단계에서 박지연 님 확인 후 진행합니다.
