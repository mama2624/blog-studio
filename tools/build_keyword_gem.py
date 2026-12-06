#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""실시간-키워드-제목-발굴-젬 — 정본에서 사본·붙여넣기 파일·해시를 다시 만든다.

  python3 repos/blog-studio/tools/build_keyword_gem.py

· 정본: .src/gems/keyword-gem-original-062624.txt  (보조 계정 스킬 지침 · 잠금 번들 안)
· 사본: .src/gems/keyword-gem-copy-062624.txt      (주 계정 사본 — 첫 줄만 다르다)

※ v2.6.0(2026-12-01) — 젬 지침 평문은 저장소에 두지 않는다. js/sealed.js(AES-256-GCM)에 들어 있고,
   고치려면 python3 tools/unseal_bundle.py 로 .src/ 에 풀어 이 스크립트를 돌린 뒤
   python3 tools/seal_bundle.py 로 다시 잠근다.
· 붙여넣기: work/bs270/keyword-gem-v270-062624.txt / -copy.txt (제미나이 편집기에 붙이는 파일)
· 로그:  gems/keyword-gem-meta.json (글자 수·bytes·sha256 — 테스트가 이 값을 본다)

정본을 고치면 이 스크립트만 돌리면 사본·붙여넣기 파일·해시가 한 번에 맞춰진다.
"""
import hashlib
import json
import os

ROOT = "/workspace"
REPO = os.path.join(ROOT, "repos/blog-studio")
GEMS = os.path.join(REPO, ".src", "gems")   # v2.6.0 — 정본·사본은 잠금 번들을 푼 .src/ 에서 읽는다
ORIG = os.path.join(GEMS, "keyword-gem-original-062624.txt")
COPY = os.path.join(GEMS, "keyword-gem-copy-062624.txt")
META = os.path.join(REPO, "gems", "keyword-gem-meta.json")   # 해시·글자 수 색인만 공개한다
PASTE_DIR = os.path.join(ROOT, "work/bs270")
PASTE_ORIG = os.path.join(PASTE_DIR, "keyword-gem-v270-062624.txt")
PASTE_COPY = os.path.join(PASTE_DIR, "keyword-gem-v270-062624-copy.txt")

COPY_HEADER = ("※ 이 Gem은 보조 계정의 '실시간 키워드·제목 발굴 젬'을 그대로 복제한 "
               "사본입니다. [원본: 보조 계정]")


def stat(text):
    return {
        "chars": len(text),
        "bytes": len(text.encode("utf-8")),
        "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "lines": text.count("\n") + 1,
    }


def main():
    orig_text = open(ORIG, encoding="utf-8").read().rstrip("\n")
    lines = orig_text.split("\n")
    old = lines[0]
    lines[0] = COPY_HEADER
    copy_text = "\n".join(lines)
    open(COPY, "w", encoding="utf-8").write(copy_text + "\n")

    os.makedirs(PASTE_DIR, exist_ok=True)
    open(PASTE_ORIG, "w", encoding="utf-8").write(orig_text)
    open(PASTE_COPY, "w", encoding="utf-8").write(copy_text + "\n")

    meta = {
        "name": "실시간-키워드-제목-발굴-젬",
        "updated": "2026-12-06",
        "note": "2026-12-06 v2.6.10 — [차별화·티스토리·AI 라벨 — 키워드 단계에서 미리 거르기] 절과 제목 검수 ⑭, [현행 기준 교차 검증] 절 보강과 검수 ⑮ 추가: 모든 수치·제도·보험·법령·지원금·정책 정보는 서로 다른 최신 1차 출처·공신력 있는 자료로 최소 2회 이상 교차 검증하고(신규 특약·최근 개정·예외·종료 여부 포함),  차별화 3원칙(① 대상·상황별 선택 기준과 비교 판정 ② 구체적 한계·단점·주의사항 1~2문장 ③ 직접 확인한 수치·현황·공식 기준)을 쓸 근거가 없는 키워드는 후순위로 내리고, 대상 블로그에서 티스토리를 빼며(신규 발행·리뉴얼 중단, 기존 글은 내부링크 전용), AI 이미지·영상 키워드면 [이번 회차 메모]에 AI 생성 콘텐츠 라벨 줄을 남긴다. "
                "2026-12-05 v2.6.9 — [연말 새해 선점 — '2027년' 새해 키워드를 먼저] 절과 제목 검수 ⑬ 추가: 연말 시즌(11월 1일~다음 해 1월 10일)에는 메인 키워드에 '2027년'을 붙인 새해 선점 키워드(달력·다이어리·가계부 / 운세·토정비결·삼재 / 지원금·혜택 / 변경 제도·법)를 10개 중 3~4개(분야마다 1개 이상) 먼저 뽑고, 연도만 붙인 넓은 말 대신 검색창에 실제로 칠 법한 말로 만들며, 확인 안 된 2027년 제도·금액·일정은 '확인 필요: (공고·발표일)'로 남긴다. "
                "2026-12-05 v2.6.8 — [현행 기준 교차 검증] 절과 제목 검수 ⑫ 추가: 지원금·제도·세법·의료비 지원의 기준·금액·대상은 올해 공식 1차 출처(정책브리핑·보조금24·복지부·국세청·건강보험공단 등)로 교차 검증하고, 이미 종료·폐지·축소된 구기준(예: 2021년 6월 종료된 암환자 의료비 지원의 건강보험료 기준)을 현행처럼 쓰지 않는다. 4대 분야 배분을 확정 기준으로 바꿨다: ① 경제·경영·복지·부동산·보험 → 행복한긍정씨(jiyn74) ② 패션·살림·미용·IT·생활팁 등 나머지 → 생활픽스(mama2624) ③ 여행(국내·해외 여행지·숙소·교통·계절) → 긍정예찬(2sunshines) ④ 건강·의학(건강방송·질병·증상·검사) → 긍정사랑(000jinjin000). 옛 '긍정사랑 휴식 중' 문구 삭제. 항목마다 `질문형 키워드` 줄(AEO)과 제목 검수 ⑪을 더하고, 수익 모델·독자 이득 통과 조건을 분야 공통으로 명시했다. "
                "2026-12-03 v2.6.4 — 제목 3층 결합(메인 키워드 + 자동완성 키워드의 좁히는 말 + "
                "연관검색어 1개를 한 문장에 · 훅 → 메인 → 자동완성 → 연관 · 쉼표·슬래시 나열 금지 · "
                "37~44자 유지 · 후보마다 '[3층: 메인 ○○ · 자동완성 ○○ · 연관 ○○]'), "
                "②층 이름을 '서브'에서 '자동완성(서브)'로 바꾸고 네이버 자동완성 확인 단계를 검색 실행 순서에 넣었다. "
                "추천 제목 예시 2건·제목 검수 ⑨ 재작성. 2026-12-01 — [키워드 3층 조합](메인 1 + 서브 2 + 연관 2~3 — 추천 제목에는 메인만, "
                "항목마다 '핵심 키워드: 메인/서브/연관' 줄)과 [월초 선점](매월 1~10일은 '12월'·'2027년'을 "
                "메인 키워드에 붙인 조합 3~4개를 먼저) 두 절과 제목 검수 ⑨⑩을 더했다. "
                "2026-11-29 — 경제·복지·취업·청약 글감용 정부 공식 1차 소스 3갈래 추가"
                "(나라일터·잡알리오 / 정책브리핑·보조금24·부처 보도자료 / 청약홈). "
                "v2.5.3 규칙·해시는 그대로 두고 키워드 젬 본문에만 [공식 1차 소스] 절과 검색 실행 순서 한 줄을 더했다.",
        "copyHeader": COPY_HEADER,
        "original": dict(stat(orig_text), file=".src/gems/keyword-gem-original-062624.txt"),
        "copy": dict(stat(copy_text), file=".src/gems/keyword-gem-copy-062624.txt"),
        "paste": {
            "original": os.path.relpath(PASTE_ORIG, ROOT),
            "copy": os.path.relpath(PASTE_COPY, ROOT),
        },
    }
    meta["replacedCopyHeader"] = old
    open(META, "w", encoding="utf-8").write(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")

    for k in ("original", "copy"):
        s = meta[k]
        print("%-8s %5d자 %6d bytes %s  %s" % (k, s["chars"], s["bytes"], s["sha256"], s["file"]))
    assert meta["original"]["chars"] != meta["copy"]["chars"]


if __name__ == "__main__":
    main()
