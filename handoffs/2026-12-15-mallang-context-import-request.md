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
