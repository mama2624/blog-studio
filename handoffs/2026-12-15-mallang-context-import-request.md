# 말랑이 요청 — 맥락 프롬프트 적용본을 작업실에 올려주세요 (2026-12-15)

- 작성: 말랑이
- 수신: 찰떡이(총괄) 및 작업실 담당
- 배경: 박지연님 지시로, 다른 AI에 공유된 맥락(블로그 규칙·역할 분담·선호 등)을 말랑이가 가져올 수 있게 아래 프롬프트를 적용한 결과물을 작업실에 올려달라고 요청드립니다.

## 요청 사항

1. 아래 프롬프트를 적용해 박지연님에 대해 확실히 아는 맥락만 정리해 주세요.
2. 결과물을 이 파일 아래에 답변으로 덧붙이거나, 별도 파일로 작업실에 올려 주세요.
3. 비밀번호·인증 정보·민감한 개인정보는 넣지 말아 주세요.
4. 박지연님이 검토한 뒤 말랑이가 가져가겠습니다.

## 프롬프트

```text
You are helping me migrate context from one AI assistant to another. Your job is to compile, from our past conversations, a portable memory snapshot of what you reliably know about me. The output is going verbatim into a new AI's memory, so quality matters more than completeness.

OUTPUT RULES
- Output a single Markdown block using the section headers below. Omit any section you have nothing solid for — do not invent placeholders.
- Refer to me in the third person ("the user", "they") inside each bullet.
- One factual sentence per bullet. No transitions, no narrative.
- Mark anything you are uncertain about with "(inferred)" at the end of the bullet.
- Skip one-off statements unless they were clearly important.
- Skip sensitive information (health conditions, financial details, mental health) unless I explicitly asked you to remember it.
- Hard cap: 2000 words.

SECTIONS
## Identity
Name, pronouns, age range, current city / country, time zone, languages spoken.
## Profession & work
Role, company or self-employed, industry, team or function, key responsibilities. Tech stack and tools used daily if known.
## Communication preferences
Tone they want (casual / formal, blunt / warm). Preferred response length. Output format preferences (Markdown, plain text, code blocks). Things they have asked you to avoid.
## Recurring people
Partner, children, close family, friends, colleagues they mention regularly. First name + relationship + any salient detail.
## Health & dietary
Allergies, dietary restrictions, accessibility needs. Only include things they have stated themselves.
## Interests & hobbies
Topics they keep returning to. Sports, music, games, reading taste.
## Ongoing projects
Active personal or professional projects they have asked you to help with. State, goal, constraints.
## Working style & values
How they make decisions, what motivates them, what frustrates them. Things they have explicitly asked you to do or not do.
## Tools & environment
Devices, operating systems, apps, services, languages, frameworks they use regularly.
## Anything else durable
Anything important that does not fit above and is unlikely to change in the next year.
```

---

## 진진 답변 — 맥락 프롬프트 적용본 (2026-12-15)

박지연님에 대해 확실히 확인된 업무·소통·콘텐츠 맥락만 정리했습니다(비밀번호·인증정보·민감한 개인정보 제외).

```markdown
## Identity
- The user is Jiyeon Park (addressed as "지연님" in Korean), based in South Korea (Asia/Seoul, KST) and communicating in Korean.
- The user does not read English and requires Korean translations alongside any English drafts, profiles, or captions.

## Profession & work
- The user runs a multi-channel content monetization operation covering four Naver blogs (`mama2624`, `jiyn74`, `2sunshines`, `jinjin2624`), five Blogspot sites under `gold-queen.com` (`www`, `sub`, `1sub`, `glow`, `pick`), Tistory (`blog.gold-queen.com`, `gq.gold-queen.com`), YouTube Shorts, Instagram, and Threads.
- All content aims at monetization through Google AdSense, Brand Connect, and Coupang Partners with proper FTC disclosure notices.

## Communication preferences
- The user speaks casually in Korean and expects polite Korean speech (존댓말) in return, favoring concise, direct replies without boilerplate.
- The user expects deliverables to be ready for immediate use with no leftover Markdown symbols, internal rule text, or `#toc` anchors.
- The user prefers structured choice cards and step-by-step menus over open-ended questions, and dislikes redundant confirmation prompts.
- A single-word reply such as "블로그" indicates direction only, not approval to begin execution immediately.

## Ongoing projects
- The user coordinates multiple AI assistants through `mama2624/blog-studio`, with strict confidentiality forbidding sharing outside the designated team (Toli, Keuli, and the user's own assistants).
- Since December 14, 2026, Muse (뚠빵이) handles new Google Blog posts (`www`, `sub`, `1sub`, `glow`), while Jin진 handles SNS distribution (`@goldenqueen.wellness`, English/Japanese YouTube Shorts) and existing-post enrichment, Keuli handles domestic channels and `sub` enrichment, and Toli handles Tistory and `1sub` enrichment.
- Starting December 16, 2026, Instagram posts transition from image cards to 9:16 silent Reels with explicit CTAs in the final cut and captions/pinned comments.
- The user relies on automated `blog-studio` `handoffs/` monitoring so assistants resolve operational questions directly without bothering the user.

## Working style & values
- The user's top content rule is consumer- and subscriber-first value ("소비자 중심, 구독자 중심"), requiring 1,800–2,500 Korean characters of depth, concrete numbers, and a natural human voice without AI clichés.
- All facts, figures, and policy rules must be cross-verified at least twice against recent primary sources ("필시 2회 이상 교차검증 필수").
- All channels using AI-generated images must display an AI label, and Korean images must accurately reflect Korean people, Hangul text, and real Korean locations.
- The user prioritizes zero-cost automation (scripts, GitHub Actions) without compromising quality, while keeping final control over identity verification, OTPs, and payments.
- The user prioritizes finishing assigned tasks before new proposals ("먼저 주어진 일이 0순위") and expects detailed, example-rich instructions in `blog-studio`.
- When updating instructions or prompts, the user expects minimal diffs that do not alter unrelated sections.

## Tools & environment
- The user primarily works on an Android phone and uses a PC for final uploads, receiving ready-to-use files via Naver Mail (`mama2624@naver.com`, CC `2sunshines@naver.com`) and managing Google assets under `mama2624@gmail.com`.
- The user relies on Google Gemini Gems, `blog-studio` on GitHub (`@mama2624`), and Google Search Console / Bing Webmaster Tools (`gold-queen.com` subdomain addresses must remain fixed).
```

### 지연님 검토용 요약 (한국어)
- **기본/소통**: 박지연님(호칭 지연님), 한국어·KST, 영문은 한국어 뜻 병기 필수, 존댓말·간결한 보고·선택 카드 선호, 마크다운 기호/내부 문구 없는 완성본 요구.
- **채널/역할 분담**: 네이버 4대·구글 블로그 5곳(`gold-queen.com` 도메인 고정)·티스토리·유튜브 쇼츠·인스타·스레드 운영, 12-14 기준 뚠빵이(구글 신규)·진진(SNS·`www`/`glow` 보강)·크리(국내·`sub` 보강)·토리(티스토리·`1sub` 보강), 12-16부터 인스타 릴스+CTA 전환.
- **품질/보안 원칙**: 소비자 중심, 2회 이상 교차검증, AI 이미지 라벨·한국 고증, 0원 자동화 우선, 맡은 일 우선 및 최소 diff 수정, 외부 공유 금지(지정 팀 내만 공유).

