# 🔍 전 블로그 공개글 전수 조사 · 6비서 교차 검증 · 수정 배정 (2026-12-19)

- **작성**: 진진 (자동 전수 스캔 `tools/check_blog_links.py`) · 2026-12-20 00:25 KST
- **스캔 범위**: 구글 블로그 5곳(`www`·`glow`·`sub`·`1sub`·`pick`) + 티스토리 3곳(`blog`·`gq`·`in`) 공개 글 **1,701편 전체**
- **근거 지시 — 박지연 님(2026-12-19 23:04~23:10 KST)**
  1. "응 그리고 블로그 글 전수 조사해서 너희 6비서가 서로 교차 검증해서 제대로 수정해"
  2. "예약 되어 있는것까지 전수 조사 검증 수정하고 수정후에도 반드시 확인작업 거쳐"
  3. "오늘 너희 6비서가 모두 투입해서 모든글에 대한 작업 마치도록해"
  4. "스캔작업도 같이 해"
  5. "수정까지 마무리후 전체다같이 다시 스캔해서 오류잡게"
- **지침 정본**: `_BIBLE.md` §2-13 (발행·수정 직후 공개 URL 전수 확인 · 예약글 사전 점검 · 수정 후 2차 재확인) · §2-13-1 (검수·무한 반복 프로토콜)
- **긴급 공지**: `handoffs/2026-12-19-full-blog-audit-notice.md`

> ## ⏰ 실행 기한 — **오늘(2026-12-19) 안으로 6비서 전원 투입, 공개글·예약 발행 대기글 전수 수정 + 2차 재확인 + 최종 전수 재스캔(Final Full Re-scan) 오류 0건까지 완료**
> 1차 수정·개별 2차 재확인이 끝나면 **전체 8개 블로그를 6비서 다 같이 다시 한 번 전수 스캔**해 잔여 오류 0건을 확인하고 최종 보고합니다(§7).

---

## 1. 전수 스캔 결과 요약

- 사이트맵(`/sitemap.xml`)에서 글 URL 전체를 모아(슬러그 추측 없음) 각 글 공개 HTML의 **본문 영역**만 파싱 → 모든 `<img>` src 와 `<a>` href(내부링크·외부링크) HTTP 상태 확인.
- 403/429 는 '확인 보류(봇 차단)' 로 따로 분류하고, 400·404·410·5xx·연결실패·형식 오류만 아래 '확정 오류' 로 셉니다. 2xx 로 도착하되 다른 경로로 리다이렉트된 링크는 '리다이렉트' 로 별도 기록합니다.

| 블로그 | 성격 | 공개 글 | 페이지 오류 | 본문 이미지(참조/고유) | 본문 링크(참조/고유) | **확정 오류** | 접속 불가 | 확인 보류(403/429) | 리다이렉트(정상 도착) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `www` | www.gold-queen.com · 구글·영문 (Daily Health & Pain Guide) | 92 | 0 | 363 / 363 | 641 / 416 | **12** | 1 | 17 | 23 |
| `glow` | glow.gold-queen.com · 구글·영문 (K-Glow & Wellness) | 16 | 0 | 98 / 98 | 114 / 97 | **7** | 3 | 4 | 3 |
| `sub` | sub.gold-queen.com · 구글·한국어 (부자닷컴) | 32 | 0 | 225 / 203 | 317 / 217 | **21** | 3 | 1 | 4 |
| `1sub` | 1sub.gold-queen.com · 구글·한국어 (골드퀸 블로그·연예/패션) | 78 | 0 | 477 / 477 | 693 / 501 | **12** | 10 | 16 | 3 |
| `pick` | pick.gold-queen.com · 구글·한국어 (골드퀸 추천템·쿠팡) | 34 | 0 | 179 / 179 | 65 / 36 | **3** | 0 | 34 | 1 |
| `blog` | blog.gold-queen.com · 티스토리 (긍정뿜뿜) | 839 | 0 | 8851 / 6697 | 7898 / 1694 | **71** | 113 | 121 | 149 |
| `gq` | gq.gold-queen.com · 티스토리 (골드퀸) | 343 | 0 | 2841 / 2066 | 2981 / 612 | **192** | 65 | 35 | 151 |
| `in` | in.gold-queen.com · 티스토리 (InsureWise) | 267 | 0 | 2382 / 1885 | 2247 / 485 | **23** | 37 | 23 | 66 |
| **합계** | 8곳 | **1701** | 0 | 15416 / 11968 | 14956 / 4058 | **341** | 232 | 251 | 400 |

### 오류 유형별 (확정 오류 · 참조 기준)

| 유형 | www | glow | sub | 1sub | pick | blog | gq | in | 합계 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 깨진 이미지 | 3 | 1 | 7 | 1 | 3 | 1 | 0 | 1 | **17** |
| 깨진 내부링크(글 없음) | 7 | 0 | 13 | 7 | 0 | 8 | 0 | 1 | **36** |
| 내부링크 오류 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | **1** |
| 잘못된 도메인 링크(`gold-queen.com/entry/…`) | 0 | 0 | 0 | 0 | 0 | 1 | 147 | 0 | **148** |
| 형식 깨진 링크(주소에 `)` 등 포함) | 0 | 0 | 0 | 1 | 0 | 21 | 42 | 12 | **76** |
| 외부링크 HTTP 오류(400·404·410·5xx) | 2 | 6 | 0 | 3 | 0 | 40 | 3 | 9 | **63** |
| 외부링크 접속 불가(연결실패·타임아웃) | 1 | 3 | 3 | 10 | 0 | 113 | 65 | 37 | **232** |

- `**확정 오류**` = 깨진 이미지 + 깨진 내부링크 + 잘못된 도메인 링크 + 형식 깨진 링크 + 외부링크 HTTP 오류(접속 불가 제외).
- `접속 불가(연결실패·타임아웃)` 는 해외 데이터센터 IP 차단·일시 장애일 수 있어 '확인 필요' 로 분리 — 담당 비서가 브라우저에서 재확인합니다.

---

## 2. 블로그별 상세 내역 (발견 오류 전수)

### 2-1. `www.gold-queen.com` — 공개 92편

- 본문 이미지 363참조 / 고유 363 · 본문 링크 641참조 / 고유 416 · 확정 오류 **12** · 접속 불가 1 · 확인 보류 17 · 리다이렉트 23

#### (www-1) 깨진 이미지 — 3건

| 글 제목 | 글 URL | 이미지 URL | 상태 | alt |
|---|---|---|---:|---|
| Cold Air Triggers Asthma? Winter Wheezing, Inhaler Ste… | https://www.gold-queen.com/2026/12/cold-air-triggers-asthma-winter-wheezing-inhaler.html | https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi0p4vBguhArkMm0SeCX6qk9bDBpJDja-U20V-e8sZMX-uqeOXWLGoZIpbkXEKw6n1llmDW30dfE-o37r9VJ_XzlXHTQGwnNpcVRBx_qDip5iJFDFn-lxELyuBNY2j9Ptg_eFBkshyx3F01nbcpkxMWEGo1nCC7oM4GadUh_0zodh_887dfEZgfWBNdbcce/s1600/06-action-plan.jpg | 404 | Written asthma action plan with inhaler and … |
| Slipped on Ice? 4 Fracture Signs in Your Wrist and Hip… | https://www.gold-queen.com/2026/12/slipped-on-ice-4-fracture-signs-wrist-hip-24-hours.html | https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjVWInkMELf1yMOy_KFiNkcGFNfF_3WvBhSO4RWmdFcvLP8mOg1YbqpjQKUBohkLBOA5L1lmhyf7vZDIDrHSIRWN_dFFjKUBM-4USIb-LMGN6HWw3vxTjO6gEpB5uEaM3NLtwQ548HEBgFaGWew22EA27eyZ_3agFRCsr5u_1mTLDZ1CbuZLJnSZ67qr1f2/s1600/02-four-signs.jpg | 404 | Four fracture warning signs after slipping o… |
| Slipped on Ice? 4 Fracture Signs in Your Wrist and Hip… | https://www.gold-queen.com/2026/12/slipped-on-ice-4-fracture-signs-wrist-hip-24-hours.html | https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjlJuMRFCsaXw7Tmd9WZ3gtuKg-0auQLupo9eHEyhiN9yo1vlcIWAJYNfLDB0VBSaaZie2FzCX_Uw5vyYepzJkOxdac2qRzB44E31ZAnMkdlVDnn2P_nEDMs-DjA0pA-oK5e1R_G5Gpxqrx7X8vce1pJiy32tIPjygFLzvdK6Qc6JX2lo3A1Do0Y8RhAbEu/s1600/04-call-now.jpg | 404 | Calling emergency help after a fall on ice w… |

#### (www-2) 깨진 내부링크 — 7건 (사이트맵 글 목록에 없음 · 대부분 404)

| 글 제목 | 글 URL | 깨진 내부링크 URL | 상태 | 추정 정상 슬러그(후보) | 앵커 |
|---|---|---|---:|---|---|
| Winter Morning Blood Pressure Surge: Home Re… | https://www.gold-queen.com/2026/12/winter-morning-blood-pressure-surge-same-day-call.html | https://www.gold-queen.com/2026/12/cold-hands-all-winter.html | 404 | https://www.gold-queen.com/2026/12/cold-hands-all-winter-circulation-warm.html | cold hands all winter |
| Slipped on Ice? 4 Fracture Signs in Your Wri… | https://www.gold-queen.com/2026/12/slipped-on-ice-4-fracture-signs-wrist-hip-24-hours.html | https://www.gold-queen.com/2026/12/cold-hands-all-winter.html | 404 | https://www.gold-queen.com/2026/12/cold-hands-all-winter-circulation-warm.html | cold hands all winter |
| Winter Morning Blood Pressure Surge: Home Re… | https://www.gold-queen.com/2026/12/winter-morning-blood-pressure-surge-same-day-call.html | https://www.gold-queen.com/2026/12/winter-morning-joint-stiffness.html | 404 | https://www.gold-queen.com/2026/12/winter-morning-joint-stiffness-how-long.html | winter morning joint stiffness |
| Slipped on Ice? 4 Fracture Signs in Your Wri… | https://www.gold-queen.com/2026/12/slipped-on-ice-4-fracture-signs-wrist-hip-24-hours.html | https://www.gold-queen.com/2026/12/winter-morning-joint-stiffness.html | 404 | https://www.gold-queen.com/2026/12/winter-morning-joint-stiffness-how-long.html | winter morning joint stiffness |
| Cold Air Triggers Asthma? Winter Wheezing, I… | https://www.gold-queen.com/2026/12/cold-air-triggers-asthma-winter-wheezing-inhaler.html | https://www.gold-queen.com/2026/12/dry-cough-worse-at-night.html | 404 | https://www.gold-queen.com/2026/12/dry-cough-worse-at-night-bedroom-fixes.html | dry cough that is worse at ni… |
| Cold Air Triggers Asthma? Winter Wheezing, I… | https://www.gold-queen.com/2026/12/cold-air-triggers-asthma-winter-wheezing-inhaler.html | https://www.gold-queen.com/2026/12/flu-48-hour-antiviral-window.html | 404 | https://www.gold-queen.com/2026/12/flu-48-hour-antiviral-window-cold-vs-flu-er-signs.html, https://www.gold-queen.com/2026/12/shingles-early-signs-72-hour-antiviral-window.html | flu 48-hour antiviral window |
| More Than 4 Drops a Day? Dry Eye Disease Wit… | https://www.gold-queen.com/2026/12/dry-eye-disease-gritty-watering-eyes-drops-cost-2026.html | https://www.gold-queen.com/2026/11/a1c-high-fasting-glucose-normal-check-order.html | 404 | https://www.gold-queen.com/2026/12/a1c-high-fasting-glucose-normal-check-order.html | A1C high but fasting glucose … |

#### (www-3) 외부링크 HTTP 오류 — 2건

| 글 제목 | 글 URL | 외부링크 URL | 상태 | 앵커 |
|---|---|---|---:|---|
| Winter Morning Joint Stiffness: How Long Is … | https://www.gold-queen.com/2026/12/winter-morning-joint-stiffness-how-long.html | https://www.cdc.gov/arthritis/living-with/index.html | 404 | CDC: Living with arthritis |
| Slipped on Ice? 4 Fracture Signs in Your Wri… | https://www.gold-queen.com/2026/12/slipped-on-ice-4-fracture-signs-wrist-hip-24-hours.html | https://www.nhs.uk/conditions/broken-wrist/ | 404 | NHS: Broken wrist (2026) |

#### (www-4) 외부링크 접속 불가(연결실패·타임아웃) — 1건 · 고유 URL 1개 (확인 필요)

| 외부링크 URL | 오류 | 등장 글 수 |
|---|---|---:|
| https://www.ata.org/about-tinnitus/ | 연결실패 | 1 |

#### (www-5) 확인 보류(403/429 봇 차단) — 17건 · 고유 URL 16개

| URL | 상태 | 등장 글 수 |
|---|---:|---:|
| https://www.mayoclinic.org/diseases-conditions/raynauds-disease/symptoms-causes/syc-20363571 | 403 | 2 |
| https://ard.bmj.com/content/69/01/70.abstract | 403 | 1 |
| https://ard.eular.org/article/S0003-4967(24)02751-1/fulltext | 403 | 1 |
| https://ard.eular.org/article/S0003-4967(24)19350-8/pdf | 403 | 1 |
| https://doi.org/10.1136/bmj.h6816 | 403 | 1 |
| https://www.cmaj.ca/content/191/15/E423 | 403 | 1 |
| https://www.kireports.org/article/S2468-0249(19)30935-0/fulltext | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/chronic-cough/symptoms-causes/syc-20351575 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/dry-eyes/symptoms-causes/syc-20371863 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/dry-skin/symptoms-causes/syc-20353885 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/menieres-disease/symptoms-causes/syc-20374910 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/osteoarthritis/symptoms-causes/syc-20351925 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/tinnitus/symptoms-causes/syc-20350156 | 403 | 1 |
| https://www.mayoclinic.org/symptoms/nosebleeds/basics/definition/sym-20050914 | 403 | 1 |
| https://www.nejm.org/doi/full/10.1056/NEJMoa2024816 | 403 | 1 |
| https://www.nejm.org/doi/full/10.1056/NEJMoa2204233 | 403 | 1 |

#### (www-6) 리다이렉트(정상 도착) — 23참조 · 23쌍 (참고)

| 원래 URL | 최종 도착 URL | 상태 |
|---|---|---:|
| https://commons.wikimedia.org/wiki/Special:FilePath/Anatomy_of_the_Human_Ear.svg?width=1000 | https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d2/Anatomy_of_the_Human_Ear.svg/1280px-Anatomy_of_the_Human_Ear.svg.png?utm_source=commons.wikimedia.org&utm_campaign=index&utm_content=thumbnail | 200 |
| https://commons.wikimedia.org/wiki/Special:FilePath/Earplug_fitting.png?width=900 | https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3a/Earplug_fitting.png/960px-Earplug_fitting.png?utm_source=commons.wikimedia.org&utm_campaign=index&utm_content=thumbnail | 200 |
| https://commons.wikimedia.org/wiki/Special:FilePath/Hearing_aid_20080620.jpg?width=1200 | https://thumb.wikimedia.org/wikipedia/commons/thumb/9/96/Hearing_aid_20080620.jpg/1280px-Hearing_aid_20080620.jpg?utm_source=commons.wikimedia.org&utm_campaign=index&utm_content=thumbnail | 200 |
| https://commons.wikimedia.org/wiki/Special:FilePath/LectroFan%20white%20noise%20machine.jpg?width=1200 | https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2d/LectroFan_white_noise_machine.jpg/1280px-LectroFan_white_noise_machine.jpg?utm_source=commons.wikimedia.org&utm_campaign=index&utm_content=thumbnail | 200 |
| https://commons.wikimedia.org/wiki/Special:FilePath/Tinnitus.jpg?width=1200 | https://thumb.wikimedia.org/wikipedia/commons/thumb/3/38/Tinnitus.jpg/1280px-Tinnitus.jpg?utm_source=commons.wikimedia.org&utm_campaign=index&utm_content=thumbnail | 200 |
| https://doi.org/10.1016/j.jaad.2021.10.065 | https://linkinghub.elsevier.com/retrieve/pii/S0190962222001906 | 200 |
| https://doi.org/10.1136/bmj.h6816 | https://www.bmj.com/lookup/doi/10.1136/bmj.h6816 | 403 |
| https://doi.org/10.3390/jcm11092490 | https://www.mdpi.com/2077-0383/11/9/2490 | 200 |
| https://doi.org/10.5664/jcsm.11390 | https://link.springer.com/article/10.5664/jcsm.11390 | 200 |
| https://medlineplus.gov/raynaudsdisease.html | https://medlineplus.gov/raynaudphenomenon.html | 200 |
| https://www.aao.org/eye-health/treatments/best-artificial-lens-IOL-cataract-surgery | https://www.aao.org/eye-health/tips-prevention/best-artificial-lens-implant-iol-cataract-surgery | 200 |
| https://www.aao.org/preferred-practice-pattern/diabetic-retinopathy-ppp | https://www.aao.org/education/preferred-practice-pattern/diabetic-retinopathy-ppp | 200 |
| https://www.cdc.gov/co/ | https://www.cdc.gov/carbon-monoxide/about/index.html | 200 |
| https://www.cdc.gov/handwashing/when-how-handwashing.html | https://www.cdc.gov/clean-hands/about/ | 200 |
| https://www.epa.gov/pesticide-registration/list-g-antimicrobial-products-registered-epa-claims-against-norovirus-feline | https://www.epa.gov/pesticide-registration/epas-registered-antimicrobial-products-effective-against-norovirus-feline | 200 |
| https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/age-related-macular-degeneration | https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/age-related-macular-degeneration | 200 |
| https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/cataracts | https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/cataracts | 200 |
| https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/cataracts/cataract-surgery | https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/cataracts/cataract-surgery | 200 |
| https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/diabetic-retinopathy | https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/diabetic-retinopathy | 200 |
| https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/dry-eye | https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/dry-eye | 200 |
| https://www.nhs.uk/conditions/cough/ | https://www.nhs.uk/symptoms/cough/ | 200 |
| https://www.nhs.uk/conditions/dry-eyes/ | https://www.nhs.uk/symptoms/dry-eyes/ | 200 |
| https://www.nhs.uk/conditions/hip-fracture/ | https://www.nhs.uk/conditions/broken-hip/ | 200 |

### 2-2. `glow.gold-queen.com` — 공개 16편

- 본문 이미지 98참조 / 고유 98 · 본문 링크 114참조 / 고유 97 · 확정 오류 **7** · 접속 불가 3 · 확인 보류 4 · 리다이렉트 3

#### (glow-1) 깨진 이미지 — 1건

| 글 제목 | 글 URL | 이미지 URL | 상태 | alt |
|---|---|---|---:|---|
| Winter Static Hair: How to Stop Flyaways and Keep Your… | https://glow.gold-queen.com/2026/12/winter-static-hair-how-to-stop-flyaways.html | https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEidreSrCVOJ8q8FVSLA7bEfSdqFK_11tFPWngU0ikuLpvAVS9VXds_di7y_QqE5qOOy992mpa8E3TU12PGCgTbo5o_lHd06Mp5pIy1H6FWlyMgIc1Iisg7MJFdTNSDEOpvko14XzG8jD2T_Mgqm-t7ILu-m-xrTTMJPSAhrrXGDVtpT9-hk01U93-JrGk/s1600-rw/media-generation-glow-hair-0-21d4bee4-6da9-4d21-808a-f1bae5d835ca.jpg | 404 | Lifestyle photo of a woman in a winter coat … |

#### (glow-2) 외부링크 HTTP 오류 — 6건

| 글 제목 | 글 URL | 외부링크 URL | 상태 | 앵커 |
|---|---|---|---:|---|
| Winter in a Seoul Cafe: A K-Glow Skincare Ro… | https://glow.gold-queen.com/2026/12/winter-in-seoul-cafe-k-glow-skincare.html | https://health.clevelandclinic.org/winter-skin-care | 404 | Cleveland Clinic — winter s… |
| Winter Sheet Mask Guide: How Often, How Long… | https://glow.gold-queen.com/2026/12/winter-sheet-mask-how-often-how-long.html | https://my.clevelandclinic.org/health/articles/face-mask | 404 | Cleveland Clinic (my.clevel… |
| Winter in a Seoul Cafe: A K-Glow Skincare Ro… | https://glow.gold-queen.com/2026/12/winter-in-seoul-cafe-k-glow-skincare.html | https://www.aad.org/public/diseases/eczema/adult/tips | 404 | American Academy of Dermato… |
| Winter Sheet Mask Guide: How Often, How Long… | https://glow.gold-queen.com/2026/12/winter-sheet-mask-how-often-how-long.html | https://www.aad.org/public/everyday-care/skin-care-basics/moisturizing | 404 | American Academy of Dermato… |
| Winter in a Seoul Cafe: A K-Glow Skincare Ro… | https://glow.gold-queen.com/2026/12/winter-in-seoul-cafe-k-glow-skincare.html | https://www.aad.org/public/everyday-care/skin-care-secrets/routine/winter-skin-care | 404 | American Academy of Dermato… |
| Winter in a Seoul Cafe: A K-Glow Skincare Ro… | https://glow.gold-queen.com/2026/12/winter-in-seoul-cafe-k-glow-skincare.html | https://www.nhs.uk/conditions/dry-skin/ | 404 | NHS — dry skin advice |

#### (glow-3) 외부링크 접속 불가(연결실패·타임아웃) — 3건 · 고유 URL 3개 (확인 필요)

| 외부링크 URL | 오류 | 등장 글 수 |
|---|---|---:|
| https://www.hanwharesort.co.kr/irsweb/resort3/tpark/tp_pay.do?tp_cd=0100 | timeout | 1 |
| https://www.kobus.co.kr | timeout | 1 |
| https://www.shinsegae.com | timeout | 1 |

#### (glow-4) 확인 보류(403/429 봇 차단) — 4건 · 고유 URL 3개

| URL | 상태 | 등장 글 수 |
|---|---:|---:|
| https://www.oliveyoung.co.kr/store/main/getBestList.do | 403 | 2 |
| https://m.oliveyoung.co.kr/m/mtn/store/information/DE25 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/dry-skin/symptoms-causes/syc-20353885 | 403 | 1 |

#### (glow-5) 리다이렉트(정상 도착) — 3참조 · 3쌍 (참고)

| 원래 URL | 최종 도착 URL | 상태 |
|---|---|---:|
| https://doi.org/10.1016/j.cjprs.2022.09.015 | https://linkinghub.elsevier.com/retrieve/pii/S2096691122000723 | 200 |
| https://doi.org/10.3390/cosmetics13060343 | https://www.mdpi.com/2079-9284/13/6/343 | 200 |
| https://www.fda.gov/drugs/understanding-over-counter-medicines/sunscreen-how-help-protect-your-skin-sun | https://www.fda.gov/drugs/nonprescription-over-counter-drugs-consumer-information/sunscreen-how-help-protect-your-skin-sun | 200 |

### 2-3. `sub.gold-queen.com` — 공개 32편

- 본문 이미지 225참조 / 고유 203 · 본문 링크 317참조 / 고유 217 · 확정 오류 **21** · 접속 불가 3 · 확인 보류 1 · 리다이렉트 4

#### (sub-1) 깨진 이미지 — 7건

| 글 제목 | 글 URL | 이미지 URL | 상태 | alt |
|---|---|---|---:|---|
| 10조 원 숨은 보험금, 1건 평균 404만 원 — 3년 소멸시효 전 5분 조회 (2026년 12… | https://sub.gold-queen.com/2026/11/hidden-insurance-money-3year-golden-time.html | https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg7Py3iq6tg3RzsTAjZ9uwZj9WDhEEiz0hb6rs6reDqNvWrkwjPY41LPA3wIGbBnijSWVoThi3045wbmAtsBCkKU72epoWo9vw5n4IO83geErQ7dfrCD5ZPSHcAfu6oHMZatIahnsgvqrVT4vIKx-lhQD9eygu9rKjcmp_rTymXo0ja33aKp-gX8EarE-E/s1600/card1.jpg | 404 | 휴면보험금 확인 카드 |
| 10조 원 숨은 보험금, 1건 평균 404만 원 — 3년 소멸시효 전 5분 조회 (2026년 12… | https://sub.gold-queen.com/2026/11/hidden-insurance-money-3year-golden-time.html | https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiILmuU0MJnk9karlM3vqTDKXcpulEGPsNRGKcJJo12aNeyG6FD6-8-9-U210q46hVaZ1-3rbs9VTtwAuGj7fl_S9_B4cgecj1jIxUJMVRZ4D66m3HWrUfCFg9sZPK_ZTCHjngqOTS2aUeJ3f1rsFTYdK_NPV4ANI7bIQK_MF2r3yVifJHo7UCR0ksQQC0/s1600/sub8-hidden.jpg | 404 | 가족 보험과 상속인 확인 이미지 |
| 10조 원 숨은 보험금, 1건 평균 404만 원 — 3년 소멸시효 전 5분 조회 (2026년 12… | https://sub.gold-queen.com/2026/11/hidden-insurance-money-3year-golden-time.html | https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEij2ybEud3eTtIzG1Alw6Xm3AhnSDn9u27UFbGzZRQd-l_6UECCX2Ez06RJNFcQT7nzYqfqzDEH3eS3hsQpC0l0xe67iUKXPZuYnGiuSL2y4IylDvgDxOsawU-e56n7e1o7J361fUUudo16hcjVewYKMVIkcxOiGk3ZfXEP2hMX9zG9s9en12qUhfkpxVLk/s1600/media-generation-hidden-info3-0-8c348c15-fc75-4223-acee-c19323de82f1.jpg | 404 | 보험금 청구 3년 소멸시효 인포그래픽 |
| 10조 원 숨은 보험금, 1건 평균 404만 원 — 3년 소멸시효 전 5분 조회 (2026년 12… | https://sub.gold-queen.com/2026/11/hidden-insurance-money-3year-golden-time.html | https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEivxEMw_ozAKbyPylAqLw_vxAvCPupmk7jzbFgzO8QBsV5kJMst4Hfo3mHmmRJNMIPJIRhaTrI71lPhQ-VM3D-1-9F-bS7Y5j-d2rg7-GWPE7aqSEwg5NWRShvxt69o2wMCa_f_5Rjs61W2ui73NOTaGAj_IShwJG45GjtsSGUtq6kZNiqW5C3KRyya8NRk/s1600/card2.jpg | 404 | 보험금 청구 서류 준비 카드 |
| 월 10만 원 3년 360만 원, 환급률 40%면 144만 원 — 해지환급금이 원금보다 적은 이유 | https://sub.gold-queen.com/2026/11/surrender-refund-less-than-premiums.html | https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEixJOHwBgL_ZGaRi8O5P40-eCP7MtSz-t-AW-xKJTf17fI7DRsWBBD_-jHRJGe1aWxTag3B9PO8nZzq-zUEnOw8_02EM4oFEbLdd_tFkyCp3QM9j81HbLTGXOGl4FKh3ekvsi4NdGWWuRjsuYx0Fc3SRjfOFymysKe6TaLDO0N8dZZkjywg4qH6sSC4fbo/s1600/card2.jpg | 404 | 해지 전 환급률표 확인 체크리스트 |
| 10조 원 숨은 보험금, 1건 평균 404만 원 — 3년 소멸시효 전 5분 조회 (2026년 12… | https://sub.gold-queen.com/2026/11/hidden-insurance-money-3year-golden-time.html | https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjgM1csJ1F2cq4oJW2loF2aOaQ1ujmvTG_Jw3v9znsIxwRjvOO6zy6U-YHWfDfuPw1f_fdUXCCLiCrUcLT4xEAaj0E8zZe4zckoDXpzcsPwsgu9-zIq6ZVSQ5hSMEdGKZVHMA8BN-9phnrbGCE00P-FiqJ0DmBbe64YzGbIgr4GpB1TGri8LDMGt-6jQlE/s1600/media-generation-hidden-info2-0-83a70229-9895-46e3-8091-b1ab65e4cfd0.jpg | 404 | 내보험찾아줌 조회 방법 인포그래픽 |
| 암보험 가입 전 건강검진, 먼저 받아야 할까? 순서를 바꾸면 달라지는 것들 | https://sub.gold-queen.com/2026/11/cancer-insurance-health-checkup-order.html | https://lh3.googleusercontent.com/d/1Js1Se1AEvyOngEGn8wtw5JrnprGvvdwz=w1200 | 500 | 실손의료비 계산기 바로가기 |

#### (sub-2) 깨진 내부링크 — 13건 (사이트맵 글 목록에 없음 · 대부분 404)

| 글 제목 | 글 URL | 깨진 내부링크 URL | 상태 | 추정 정상 슬러그(후보) | 앵커 |
|---|---|---|---:|---|---|
| 교육비 세액공제 15%, 취학 전 학원비와 대학생 등록금 한도가 갈리는 기준 | https://sub.gold-queen.com/2026/12/education-tax-credit-15-300-900.html | https://sub.gold-queen.com/2026/12/170-0-3.html | 404 | — | 월세 세액공제 기준 |
| 55세 전 해지 16.5%: 연금저축·IRP 12월에 깨면 세액공제 495만 원… | https://sub.gold-queen.com/2026/12/irp-12-165-495-66.html | https://sub.gold-queen.com/2026/11/gyeonggi-youth-basic-income-2026.html | 404 | — | 경기도 청년기본소득 신청 조건과 지급일 확인하기 |
| 5일 남으면 57만 원: 남은 연차수당 3초 계산기 \| 월 통상임금만 넣으면 예… | https://sub.gold-queen.com/2026/11/annual-leave-allowance-calculator-2026.html | https://sub.gold-queen.com/2026/11/gyeonggi-youth-basic-income-2026.html | 404 | — | 경기도 청년기본소득 신청 조건과 지급일 확인하기 |
| 직접 선임 50% vs 현물급부 0원: 운전자보험 변호사비, 2027년 갱신 전… | https://sub.gold-queen.com/2026/12/driver-insurance-vs-auto-insurance-2027.html | https://sub.gold-queen.com/2026/12/gyeonggi-fire-insurance-auto-enrollment.html | 404 | https://sub.gold-queen.com/2026/11/gyeonggi-fire-insurance-auto-enrollment.html | 경기도민 화재보험 자동가입, 보상 범위 확인하기 |
| 건강보험료 환급금 조회·신청 — 3년 안에 찾지 않으면 사라지는 내 돈 | https://sub.gold-queen.com/2026/11/health-insurance-premium-refund-check-claim.html | https://sub.gold-queen.com/2026/11/silson-generation-1to5-comparison.html | 404 | https://sub.gold-queen.com/2026/11/silson-generation-comparison-tool.html | 실손보험 세대별 차이 정리 |
| 10조 원 숨은 보험금, 1건 평균 404만 원 — 3년 소멸시효 전 5분 조회… | https://sub.gold-queen.com/2026/11/hidden-insurance-money-3year-golden-time.html | https://sub.gold-queen.com/2026/11/insurance-claim-denied-appeal.html | 404 | https://sub.gold-queen.com/2026/11/insurance-claim-denied-checklist.html, https://sub.gold-queen.com/2026/11/insurance-claim-period-3year-statute.html, https://sub.gold-queen.com/2026/11/cancer-insurance-claim-documents.html | 보험금 거절 시 대응법 |
| 마감 한 달 전 접수: 보험금 청구 기간과 3년 소멸시효 — 마감일 계산과 서류… | https://sub.gold-queen.com/2026/11/insurance-claim-period-3year-statute.html | https://sub.gold-queen.com/2026/11/blog-post_30.html | 429 | https://sub.gold-queen.com/2026/12/blog-post.html, https://sub.gold-queen.com/2026/12/blog-post_12.html | 실손의료보험 청구 서류와 앱 청구 방법 |
| 마감 한 달 전 접수: 보험금 청구 기간과 3년 소멸시효 — 마감일 계산과 서류… | https://sub.gold-queen.com/2026/11/insurance-claim-period-3year-statute.html | https://sub.gold-queen.com/2026/12/blog-post_9.html | 404 | https://sub.gold-queen.com/2026/12/blog-post.html, https://sub.gold-queen.com/2026/12/blog-post_12.html | 자동차보험 대인·대물 보상한도와 자기부담금 |
| 마감 한 달 전 접수: 보험금 청구 기간과 3년 소멸시효 — 마감일 계산과 서류… | https://sub.gold-queen.com/2026/11/insurance-claim-period-3year-statute.html | https://sub.gold-queen.com/2026/11/blog-post_29.html | 404 | https://sub.gold-queen.com/2026/12/blog-post.html, https://sub.gold-queen.com/2026/12/blog-post_12.html | 암보험 진단금, 가입금액 얼마가 적당할까 |
| 마감 한 달 전 접수: 보험금 청구 기간과 3년 소멸시효 — 마감일 계산과 서류… | https://sub.gold-queen.com/2026/11/insurance-claim-period-3year-statute.html | https://sub.gold-queen.com/2026/11/blog-post_19.html | 404 | https://sub.gold-queen.com/2026/12/blog-post.html, https://sub.gold-queen.com/2026/12/blog-post_12.html | 건강보험 본인부담상한제 환급 신청 |
| 마감 한 달 전 접수: 보험금 청구 기간과 3년 소멸시효 — 마감일 계산과 서류… | https://sub.gold-queen.com/2026/11/insurance-claim-period-3year-statute.html | https://sub.gold-queen.com/2026/11/blog-post_23.html | 404 | https://sub.gold-queen.com/2026/12/blog-post.html, https://sub.gold-queen.com/2026/12/blog-post_12.html | 태아보험 가입 시기와 특약 구성 |
| 마감 한 달 전 접수: 보험금 청구 기간과 3년 소멸시효 — 마감일 계산과 서류… | https://sub.gold-queen.com/2026/11/insurance-claim-period-3year-statute.html | https://sub.gold-queen.com/2026/12/blog-post_8.html | 404 | https://sub.gold-queen.com/2026/12/blog-post.html, https://sub.gold-queen.com/2026/12/blog-post_12.html | 치아보험 임플란트 보장 한도와 면책기간 |
| 마감 한 달 전 접수: 보험금 청구 기간과 3년 소멸시효 — 마감일 계산과 서류… | https://sub.gold-queen.com/2026/11/insurance-claim-period-3year-statute.html | https://sub.gold-queen.com/2026/11/blog-post_26.html | 404 | https://sub.gold-queen.com/2026/12/blog-post.html, https://sub.gold-queen.com/2026/12/blog-post_12.html | 운전자보험 벌금·변호사선임비용·교통사고처리지원금 |

#### (sub-3) 내부링크 오류 — 1건

| 글 제목 | 글 URL | 깨진 URL | 상태 | 비고 |
|---|---|---|---:|---|
| 마감 한 달 전 접수: 보험금 청구 기간과 3년 소멸시효 — 마감일 계산과 서류… | https://sub.gold-queen.com/2026/11/insurance-claim-period-3year-statute.html | https://sub.gold-queen.com/p/blog-page_9.html | 404 | 정부 지원금·보험 계산기 허브 |

#### (sub-4) 외부링크 접속 불가(연결실패·타임아웃) — 3건 · 고유 URL 3개 (확인 필요)

| 외부링크 URL | 오류 | 등장 글 수 |
|---|---|---:|
| https://www.kbinsure.co.kr/CG302130001.ec | timeout | 1 |
| https://www.kbinsure.co.kr/CG306080001.ec | timeout | 1 |
| https://www.kbinsure.co.kr/CG802130001.ec | timeout | 1 |

#### (sub-5) 확인 보류(403/429 봇 차단) — 1건 · 고유 URL 1개

| URL | 상태 | 등장 글 수 |
|---|---:|---:|
| https://www.kukinews.com/article/view/kuk202612010164 | 403 | 1 |

#### (sub-6) 리다이렉트(정상 도착) — 4참조 · 2쌍 (참고)

| 원래 URL | 최종 도착 URL | 상태 |
|---|---|---:|
| https://fine.fss.or.kr/ | https://fine.fss.or.kr/fine/main/main.do?menuNo=900000 | 200 |
| https://www.fss.or.kr/ | https://www.fss.or.kr/fss/main/main.do?menuNo=200000 | 200 |

### 2-4. `1sub.gold-queen.com` — 공개 78편

- 본문 이미지 477참조 / 고유 477 · 본문 링크 693참조 / 고유 501 · 확정 오류 **12** · 접속 불가 10 · 확인 보류 16 · 리다이렉트 3

#### (1sub-1) 깨진 이미지 — 1건

| 글 제목 | 글 URL | 이미지 URL | 상태 | alt |
|---|---|---|---:|---|
| 미스터트롯3 진 김용빈·선 손빈아·미 천록담, TOP7 최종 순위 \| 골드퀸 블로그 | https://1sub.gold-queen.com/2024/08/adsbygoogle-window.html | https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgFCwzXo6xWtPUh7rt5SV2TZhJllpapLzmAa6gwasy23N35cw5wkTK288zIQVPSY9-jjszGG0CNx4M7Ab35eEtUfZBfJfUPZVCpjmcmvf7gtLCudCywtocMTsapdGHev16w0cULZUDwduxVrXlhjvDW17d6iGXZwsbkYtLJQqcbF9hcWfcOMsMeoKcmk/w640-h344-rw/%EA%B9%80%EC%84%B1%EC%A3%BC.webp | 404 | 미스터트롯김성주 |

#### (1sub-2) 깨진 내부링크 — 7건 (사이트맵 글 목록에 없음 · 대부분 404)

| 글 제목 | 글 URL | 깨진 내부링크 URL | 상태 | 추정 정상 슬러그(후보) | 앵커 |
|---|---|---|---:|---|---|
| 겨울 장갑 고르는 법, 니트·가죽·스키 장갑 소재별 보온과 사이즈 체크 \| 골드… | https://1sub.gold-queen.com/2026/12/winter-gloves-guide.html | https://1sub.gold-queen.com/2026/12/winter-muffler-styling.html | 404 | https://1sub.gold-queen.com/2026/12/winter-muffler-styling-2026.html | 겨울 머플러 매는 법 5가지 |
| 겨울 저녁 스킨케어 루틴, 건조한 밤 피부를 편안하게 지키는 순서 \| 골드퀸 블… | https://1sub.gold-queen.com/2026/12/winter-evening-skincare-routine.html | https://1sub.gold-queen.com/2026/12/2026-3.html | 404 | https://1sub.gold-queen.com/2024/08/2.html, https://1sub.gold-queen.com/2026/12/aaa-2026-4.html | 겨울 핸드크림 바르는 법과 손 보습 관리 |
| 겨울 저녁 스킨케어 루틴, 건조한 밤 피부를 편안하게 지키는 순서 \| 골드퀸 블… | https://1sub.gold-queen.com/2026/12/winter-evening-skincare-routine.html | https://1sub.gold-queen.com/2026/12/2026-5.html | 404 | https://1sub.gold-queen.com/2024/08/2.html, https://1sub.gold-queen.com/2026/12/aaa-2026-4.html | 겨울 립밤 바르는 순서와 입술 보습 관리 |
| 겨울 저녁 스킨케어 루틴, 건조한 밤 피부를 편안하게 지키는 순서 \| 골드퀸 블… | https://1sub.gold-queen.com/2026/12/winter-evening-skincare-routine.html | https://1sub.gold-queen.com/2026/12/blog-post_12.html | 404 | https://1sub.gold-queen.com/2026/12/blog-post.html | 겨울철 바디로션 바르는 법과 보습 루틴 |
| 겨울 저녁 스킨케어 루틴, 건조한 밤 피부를 편안하게 지키는 순서 \| 골드퀸 블… | https://1sub.gold-queen.com/2026/12/winter-evening-skincare-routine.html | https://1sub.gold-queen.com/2026/12/blog-post_47.html | 429 | https://1sub.gold-queen.com/2026/12/blog-post.html | 가습기 관리법과 겨울 실내 습도 맞추기 |
| 미스터트롯3 진 김용빈·선 손빈아·미 천록담, TOP7 최종 순위 \| 골드퀸 블… | https://1sub.gold-queen.com/2024/08/adsbygoogle-window.html | https://1sub.gold-queen.com/2025/11/blog-post_30.html | 404 | https://1sub.gold-queen.com/2026/12/blog-post.html | 연말시상식 방송 일정과 중계 채널을 정리한 글 |
| 미스터트롯3 진 김용빈·선 손빈아·미 천록담, TOP7 최종 순위 \| 골드퀸 블… | https://1sub.gold-queen.com/2024/08/adsbygoogle-window.html | https://1sub.gold-queen.com/2025/12/sbs.html | 429 | https://1sub.gold-queen.com/2026/12/sbs-drama-awards-2026-daesang-candidates.html | SBS 연기대상 후보와 방송 일정을 정리한 글 |

#### (1sub-3) 형식 깨진 링크(주소에 `)`·공백 포함) — 1건

| 글 제목 | 글 URL | 깨진 URL | 상태 |
|---|---|---|---:|
| 25,100원 레티날좀 필오프 마스크, 40분은 피부과 20분의 두 배예요 \| … | https://1sub.gold-queen.com/2026/12/retinalosome-peel-off-mask-40min.html | https://%20%20/2026/12/4050-night-care-vs-lifting.html | None |

#### (1sub-4) 외부링크 HTTP 오류 — 3건

| 글 제목 | 글 URL | 외부링크 URL | 상태 | 앵커 |
|---|---|---|---:|---|
| 미스터트롯4 12월 17일 첫방송, 진 김용빈 이후 달라진 점 4가지 \| 골드퀸… | https://1sub.gold-queen.com/2024/08/3-2.html | http://broadcast.tvchosun.com/broadcast/program/2/C202600121/bbs/11856/C202600121_9/721218.cstv | 404 | 미스터트롯4 방청 모집 공지(2026.11.25) |
| 겨울 온천과 제철 식도락, 1박2일·당일치기 5개 코스 총정리 (입욕료·시세·이… | https://1sub.gold-queen.com/2026/12/winter-onsen-food-5.html | https://www.dukgu.com/dg/ | 404 | 덕구온천 호텔·콘도 공식 안내 |
| 덕구온천 42.4℃ 자연용출, 강구항 대게와 묶는 경북 북부 1박2일 \| 골드퀸… | https://1sub.gold-queen.com/2026/12/winter-onsen-deokgu-snowcrab.html | https://www.dukgu.com/dg/ | 404 | 덕구온천 호텔·콘도 공식 안내 |

#### (1sub-5) 외부링크 접속 불가(연결실패·타임아웃) — 10건 · 고유 URL 9개 (확인 필요)

| 외부링크 URL | 오류 | 등장 글 수 |
|---|---|---:|
| https://www.hanwharesort.co.kr/irsweb/resort3/tpark/tp_pay.do?tp_cd=0100 | timeout | 2 |
| https://casenote.kr/%EA%B3%B5%EC%A0%95%EA%B1%B0%EB%9E%98%EC%9C%84%EC%9B%90%ED%9A%8C/%EC%95%BD%EC%8B%9D2026-002 | timeout | 1 |
| https://www.fashionn.com/board/read_new.php?number=63394 | timeout | 1 |
| https://www.fashionn.com/board/read_new.php?number=63396&page=1&table=1023 | timeout | 1 |
| https://www.superdryasia.com/goods?id=SDMJDFQ02DBE | 연결실패 | 1 |
| https://www.trip1122.com/2026/11/boseong-beolgyo-koryo-hoegwan-cockle-menu-price-parking-guide.html | 연결실패 | 1 |
| https://www.xportsnews.com/article/2226921 | 연결실패 | 1 |
| https://www.yakup.com/news/index.html?mode=view&nid=335366 | 연결실패 | 1 |
| https://www.ytn.co.kr/_ln/0117_202501161356300248 | 연결실패 | 1 |

#### (1sub-6) 확인 보류(403/429 봇 차단) — 16건 · 고유 URL 16개

| URL | 상태 | 등장 글 수 |
|---|---:|---:|
| https://academic.oup.com/bjd/article/186/5/875/6705669 | 403 | 1 |
| https://doi.org/10.1097/dss.0000000000001653 | 403 | 1 |
| https://www.bntnews.co.kr/article/view/bnt202612070220 | 403 | 1 |
| https://www.bobbibrown.co.kr/product/2321/148119/makeup/8-well-eye-shadow-palette | 403 | 1 |
| https://www.bobbibrown.co.kr/product/2339/148123/makeup/lips | 403 | 1 |
| https://www.dior.com/ko_kr/beauty/products/%EB%94%94%EC%98%AC-%EB%B0%B1%EC%8A%A4%ED%85%8C%EC%9D%B4%EC%A7%80-%EA%B8%80%EB%A1%9C%EC%9A%B0-%EB%A7%A5%EC%8B%9C%EB%A7%88%EC%9D%B4%EC%A0%80-%ED%8C%94%EB%A0%88%ED%8A%B8-Y0000104.html | 403 | 1 |
| https://www.dior.com/ko_kr/beauty/products/%EB%94%94%EC%98%AC-%EB%B0%B1%EC%8A%A4%ED%85%8C%EC%9D%B4%EC%A7%80-%EC%95%84%EC%9D%B4-%ED%8C%94%EB%A0%88%ED%8A%B8-Y0012000.html | 403 | 1 |
| https://www.dior.com/ko_kr/beauty/products/%EB%94%94%EC%98%AC-%EB%B0%B1%EC%8A%A4%ED%85%8C%EC%9D%B4%EC%A7%80-%ED%99%80%EB%A6%AC%EB%8D%B0%EC%9D%B4---%EA%B8%80%EB%A0%88%EC%9D%B4%EC%A6%88%EB%93%9C-%ED%97%88%EB%8B%88-%ED%8A%B8%EB%A6%AC%EC%98%A4-Y2100142.html | 403 | 1 |
| https://www.hankyung.com/article/2026120381461 | 403 | 1 |
| https://www.hankyung.com/article/202612051211K | 403 | 1 |
| https://www.iso.org/standard/61439.html | 403 | 1 |
| https://www.jomalone.co.kr/product/25946/146652/colognes/vanilla-scotch-cologne | 403 | 1 |
| https://www.lancome-usa.com/makeup/lip-makeup/hapta-adaptive-lipstick-applicator/01310-LAC.html | 403 | 1 |
| https://www.oliveyoung.co.kr/store/goods/getGoodsDetail.do?goodsNo=A000000204497 | 403 | 1 |
| https://www.oliveyoung.co.kr/store/goods/getGoodsDetail.do?goodsNo=A000000254803 | 403 | 1 |
| https://www.yslbeautykr.com/ko_KR/product/%EC%95%84%EC%9D%B4-%ED%8C%94%EB%A0%88%ED%8A%B8/%EA%BE%B8%EB%9B%B0%EB%A5%B4-%EB%AF%B8%EB%8B%88-%ED%81%B4%EB%9F%AC%EC%B9%98/APAC-100382-YSL.html | 403 | 1 |

#### (1sub-7) 리다이렉트(정상 도착) — 3참조 · 3쌍 (참고)

| 원래 URL | 최종 도착 URL | 상태 |
|---|---|---:|
| https://doi.org/10.1016/j.jtv.2024.06.012 | https://linkinghub.elsevier.com/retrieve/pii/S0965206X24000871 | 200 |
| https://doi.org/10.1097/dss.0000000000001653 | https://journals.lww.com/00042728-201901000-00017 | 403 |
| https://www.korea.kr/news/policyNewsView.do?newsId=148896730 | https://www.korea.kr/multi/visualNewsView.do?newsId=148896730 | 200 |

### 2-5. `pick.gold-queen.com` — 공개 34편

- 본문 이미지 179참조 / 고유 179 · 본문 링크 65참조 / 고유 36 · 확정 오류 **3** · 접속 불가 0 · 확인 보류 34 · 리다이렉트 1

#### (pick-1) 깨진 이미지 — 3건

| 글 제목 | 글 URL | 이미지 URL | 상태 | alt |
|---|---|---|---:|---|
| 풀라스 복합식 가습기 7L, 100도 살균 139,780원 겨울템 | https://pick.gold-queen.com/2026/12/7l-100-139780.html | https://thumbnail.coupangcdn.com/thumbnails/remote/640x640ex/image/vendor_inventory/4d57/6b645bf0652d3f428257a57bd7dae431624dd5122a9b10b7b81504a85949.jpg | 404 | 풀라스 복합식 가습기 7L |
| 풀라스 복합식 가습기 7L, 100도 살균 139,780원 겨울템 | https://pick.gold-queen.com/2026/12/7l-100-139780.html | https://thumbnail.coupangcdn.com/thumbnails/remote/640x640ex/image/vendor_inventory/adf6/a6ae20cd51e1bfc632ac32ac775c426859b3ba902b7c32ab6d88b7184ffaa08.jpg | 404 | 풀라스 복합식 가습기 7L |
| SNS 화제 얼굴 작아 보이는 레트로 비니 1+1 12,500원 | https://pick.gold-queen.com/2026/12/sns-11-12500.html | https://thumbnail.coupangcdn.com/thumbnails/remote/640x640ex/image/vendor_inventory/d9e8/7fd51081a5a0215a677b9d88027e5c110830a93f35b2e6b66e4a5b7b68bd.png | 404 | 얼굴 작아 보이는 레트로 셔링 스트링 비니 |

#### (pick-2) 확인 보류(403/429 봇 차단) — 34건 · 고유 URL 34개

| URL | 상태 | 등장 글 수 |
|---|---:|---:|
| https://link.coupang.com/a/jAi03X17VQ | 403 | 1 |
| https://link.coupang.com/a/jAi2HA78KW | 403 | 1 |
| https://link.coupang.com/a/jAiXCK0Erk | 403 | 1 |
| https://link.coupang.com/a/jAiZsPt9kO | 403 | 1 |
| https://link.coupang.com/a/joQexnrVhQ | 403 | 1 |
| https://link.coupang.com/a/joRDigXyLs | 403 | 1 |
| https://link.coupang.com/a/joRhTLF5Ua | 403 | 1 |
| https://link.coupang.com/a/joRp9Gtvpd | 403 | 1 |
| https://link.coupang.com/a/joRwTgFmuW | 403 | 1 |
| https://link.coupang.com/a/jp220mEVVs | 403 | 1 |
| https://link.coupang.com/a/jp2GO87WEu | 403 | 1 |
| https://link.coupang.com/a/jp2TYmVhV6 | 403 | 1 |
| https://link.coupang.com/a/jp2t6VqCNU | 403 | 1 |
| https://link.coupang.com/a/jr7CY4q5S0 | 403 | 1 |
| https://link.coupang.com/a/jr7FPplvmm | 403 | 1 |
| https://link.coupang.com/a/jr7qW4JhXE | 403 | 1 |
| https://link.coupang.com/a/jr7zqq2u0i | 403 | 1 |
| https://link.coupang.com/a/jt24Fkz0YC | 403 | 1 |
| https://link.coupang.com/a/jt27oyS4Hc | 403 | 1 |
| https://link.coupang.com/a/jt3azqYHts | 403 | 1 |
| https://link.coupang.com/a/jt3hdOcyY0 | 403 | 1 |
| https://link.coupang.com/a/jtF0yNnKCG | 403 | 1 |
| https://link.coupang.com/a/jtF7cm0nN6 | 403 | 1 |
| https://link.coupang.com/a/jtFIoxJF1w | 403 | 1 |
| https://link.coupang.com/a/jtFS0nYpVI | 403 | 1 |
| https://link.coupang.com/a/jvi5xuQ6tU | 403 | 1 |
| https://link.coupang.com/a/jw06ybTglw | 403 | 1 |
| https://link.coupang.com/a/jw0Bn0Vr9o | 403 | 1 |
| https://link.coupang.com/a/jw0HVdVGoe | 403 | 1 |
| https://link.coupang.com/a/jw0RHQvGO4 | 403 | 1 |
| https://link.coupang.com/a/jyE2h4N0YS | 403 | 1 |
| https://link.coupang.com/a/jyEPtkgPTM | 403 | 1 |
| https://link.coupang.com/a/jyFcsjabWm | 403 | 1 |
| https://link.coupang.com/a/jyFi2EhcgC | 403 | 1 |

#### (pick-3) 리다이렉트(정상 도착) — 1참조 · 1쌍 (참고)

| 원래 URL | 최종 도착 URL | 상태 |
|---|---|---:|
| https://toss.shopping/_m/pgzpEiX7 | https://toss.shopping/t/2452983021?k=123b0832-4a3d-408f-86d9-215106507ae9&referrer=affiliate&_minDeployedAt=20261207220000&_minVerAos=5.256.1&_minVerIos=5.255.0 | 200 |

### 2-6. `blog.gold-queen.com` — 공개 839편

- 본문 이미지 8851참조 / 고유 6697 · 본문 링크 7898참조 / 고유 1694 · 확정 오류 **71** · 접속 불가 113 · 확인 보류 121 · 리다이렉트 149

#### (blog-1) 깨진 이미지 — 1건

| 글 제목 | 글 URL | 이미지 URL | 상태 | alt |
|---|---|---|---:|---|
| 올여름, 어디로 떠날까? 전국 당일치기 피서지 총정리 BEST 24 | https://blog.gold-queen.com/entry/%EC%98%AC%EC%97%AC%EB%A6%84-%EC%96%B4%EB%94%94%EB%A1%9C-%EB%96%A0%EB%82%A0%EA%B9%8C-%EC%A0%84%EA%B5%AD-%EB%8B%B9%EC%9D%BC%EC%B9%98%EA%B8%B0-%ED%94%BC%EC%84%9C%EC%A7%80-%EC%B4%9D%EC%A0%95%EB%A6%AC-BEST-24 | https://blog.kakaocdn.net/dna/bnFzMd/btsPBiwDJkl/AAAAAAAAAAAAAAAAAAAAAPV_QPUTsy3MAZlPQvpzZ_nfDOmrHsPB3f_4Akraeerb/img.png?credential=yqXZFxpELC7KVnFOS48ylbz2pIh7yKj8&expires=1753973999&allow_ip=&allow_referer=&signature=UYNZV3DUQ6z2tsIUE%2F%2FmA4XosRc%3D | 410 |  |

#### (blog-2) 깨진 내부링크 — 8건 (사이트맵 글 목록에 없음 · 대부분 404)

| 글 제목 | 글 URL | 깨진 내부링크 URL | 상태 | 추정 정상 슬러그(후보) | 앵커 |
|---|---|---|---:|---|---|
| 미스터트롯3, 당신의 트로트 스타가 탄생합니다! 참가신청, 투표방법, 투표하러가기 | https://blog.gold-queen.com/entry/%EB%AF%B8%EC%8A%A4%ED%84%B0%ED%8A%B8%EB%A1%AF3-%EB%8B%B9%EC%8B%A0%EC%9D%98-%ED%8A%B8%EB%A1%9C%ED%8A%B8-%EC%8A%A4%ED%83%80%EA%B0%80-%ED%83%84%EC%83%9D%ED%95%A9%EB%8B%88%EB%8B%A4-%EC%A0%9C2%EC%9D%98-%EC%9E%84%EC%98%81%EC%9B%85-%EA%B8%80%EB%A1%9C%EB%B2%8C-%EC%8A%A4%ED%83%80%EB%A1%9C-%EB%8F%84%EC%95%BD%ED%95%A0-%EC%A3%BC%EC%9D%B8%EA%B3%B5%EC%9D%80-%EB%88%84%EA%B5%AC-%EB%82%98%EC%9D%B4-%EC%A0%9C%ED%95%9C-%EC%97%86%EB%8A%94-%EB%8F%84%EC%A0%84-%EC%9D%B4%EB%B2%88%EC%97%94-%EB%8B%B9%EC%8B%A0%EC%9D%B4-%ED%8A%B8%EB%A1%9C%ED%8A%B8-%EC%8A%A4%ED%83%80%EC%9E%85%EB%8B%88%EB%8B%A4 | https://sub.gold-queen.com/2024/08/adsbygoogle-window.html | 404 | — |  |
| 경도인지장애 부터 치매까지 뇌 건강을 지키는 방법 | https://blog.gold-queen.com/entry/%EA%B2%BD%EB%8F%84%EC%9D%B8%EC%A7%80%EC%9E%A5%EC%95%A0-%EB%B6%80%ED%84%B0-%EC%B9%98%EB%A7%A4%EA%B9%8C%EC%A7%80-%EB%87%8C-%EA%B1%B4%EA%B0%95%EC%9D%84-%EC%A7%80%ED%82%A4%EB%8A%94-%EB%B0%A9%EB%B2%95 | https://sub.gold-queen.com/2024/08/1.html | 404 | — | 치매와 건망증에대해 알아보기 |
| 경도인지장애 부터 치매까지 뇌 건강을 지키는 방법 | https://blog.gold-queen.com/entry/%EA%B2%BD%EB%8F%84%EC%9D%B8%EC%A7%80%EC%9E%A5%EC%95%A0-%EB%B6%80%ED%84%B0-%EC%B9%98%EB%A7%A4%EA%B9%8C%EC%A7%80-%EB%87%8C-%EA%B1%B4%EA%B0%95%EC%9D%84-%EC%A7%80%ED%82%A4%EB%8A%94-%EB%B0%A9%EB%B2%95 | https://sub.gold-queen.com/2024/08/2.html | 404 | — | 치매로부터 기억력을 지키는 방법 |
| 경도인지장애 부터 치매까지 뇌 건강을 지키는 방법 | https://blog.gold-queen.com/entry/%EA%B2%BD%EB%8F%84%EC%9D%B8%EC%A7%80%EC%9E%A5%EC%95%A0-%EB%B6%80%ED%84%B0-%EC%B9%98%EB%A7%A4%EA%B9%8C%EC%A7%80-%EB%87%8C-%EA%B1%B4%EA%B0%95%EC%9D%84-%EC%A7%80%ED%82%A4%EB%8A%94-%EB%B0%A9%EB%B2%95 | https://sub.gold-queen.com/2024/08/3.html | 404 | — | 치매예방을 위한 생활 습관 |
| 알코올성 간질환 초기 증상부터 예방법까지 당신의 간이 위험하다 간 건강을 위한 … | https://blog.gold-queen.com/entry/%EC%95%8C%EC%BD%94%EC%98%AC%EC%84%B1-%EA%B0%84%EC%A7%88%ED%99%98-%EC%B4%88%EA%B8%B0-%EC%A6%9D%EC%83%81%EB%B6%80%ED%84%B0-%EC%98%88%EB%B0%A9%EB%B2%95%EA%B9%8C%EC%A7%80-%EB%8B%B9%EC%8B%A0%EC%9D%98-%EA%B0%84%EC%9D%B4-%EC%9C%84%ED%97%98%ED%95%98%EB%8B%A4-%EA%B0%84-%EA%B1%B4%EA%B0%95%EC%9D%84-%EC%9C%84%ED%95%9C-%EC%8B%A4%EC%B2%9C%EB%B2%95-%EC%A7%80%EA%B8%88-%EC%8B%9C%EC%9E%91%ED%95%98%EC%84%B8%EC%9A%94 | https://sub.gold-queen.com/2024/08/1_20.html | 404 | — | 알콜성 간질환 개요와 원인 알아보기 |
| 알코올성 간질환 초기 증상부터 예방법까지 당신의 간이 위험하다 간 건강을 위한 … | https://blog.gold-queen.com/entry/%EC%95%8C%EC%BD%94%EC%98%AC%EC%84%B1-%EA%B0%84%EC%A7%88%ED%99%98-%EC%B4%88%EA%B8%B0-%EC%A6%9D%EC%83%81%EB%B6%80%ED%84%B0-%EC%98%88%EB%B0%A9%EB%B2%95%EA%B9%8C%EC%A7%80-%EB%8B%B9%EC%8B%A0%EC%9D%98-%EA%B0%84%EC%9D%B4-%EC%9C%84%ED%97%98%ED%95%98%EB%8B%A4-%EA%B0%84-%EA%B1%B4%EA%B0%95%EC%9D%84-%EC%9C%84%ED%95%9C-%EC%8B%A4%EC%B2%9C%EB%B2%95-%EC%A7%80%EA%B8%88-%EC%8B%9C%EC%9E%91%ED%95%98%EC%84%B8%EC%9A%94 | https://sub.gold-queen.com/2024/08/2_20.html | 404 | — | 알콜성 간질환 예방과 치료 알아보기 |
| 알코올성 간질환 초기 증상부터 예방법까지 당신의 간이 위험하다 간 건강을 위한 … | https://blog.gold-queen.com/entry/%EC%95%8C%EC%BD%94%EC%98%AC%EC%84%B1-%EA%B0%84%EC%A7%88%ED%99%98-%EC%B4%88%EA%B8%B0-%EC%A6%9D%EC%83%81%EB%B6%80%ED%84%B0-%EC%98%88%EB%B0%A9%EB%B2%95%EA%B9%8C%EC%A7%80-%EB%8B%B9%EC%8B%A0%EC%9D%98-%EA%B0%84%EC%9D%B4-%EC%9C%84%ED%97%98%ED%95%98%EB%8B%A4-%EA%B0%84-%EA%B1%B4%EA%B0%95%EC%9D%84-%EC%9C%84%ED%95%9C-%EC%8B%A4%EC%B2%9C%EB%B2%95-%EC%A7%80%EA%B8%88-%EC%8B%9C%EC%9E%91%ED%95%98%EC%84%B8%EC%9A%94 | https://sub.gold-queen.com/2024/08/3_20.html | 404 | — | 알콜성 간질환 사례와 관리법 알아보기 |
| (1+1)2024 희망두배 청년통장-신청자격, 방법, 기간, 제출서류, 중복가입 | https://blog.gold-queen.com/entry/2024-%ED%9D%AC%EB%A7%9D%EB%91%90%EB%B0%B0-%EC%B2%AD%EB%85%84%ED%86%B5%EC%9E%A5-%EC%8B%A0%EC%B2%AD%EC%9E%90%EA%B2%A9-%EB%B0%A9%EB%B2%95-%EA%B8%B0%EA%B0%84-%EC%A0%9C%EC%B6%9C%EC%84%9C%EB%A5%98-%EC%A4%91%EB%B3%B5%EA%B0%80%EC%9E%85 | https://blog.gold-queen.com/entry/www.juso.go.kr | 404 | — | 나의 주민센터 확인하기 |

#### (blog-3) 잘못된 도메인 링크(`https://gold-queen.com/entry/…`, 서브도메인 누락) — 1건 · 고유 URL 1개 · 1편

→ 티스토리 글 안에서 `gq.gold-queen.com` 대신 `gold-queen.com` 으로 적혀 모두 404. 치환안(60 fixable / 12 no_target)은 토리 보고 `handoffs/2026-12-19-tistory-3-audit-tori.md` 참고.

| 글 제목 | 글 URL | 깨진 링크 수 |
|---|---|---:|
| 지방세의 뜻, 종류, 조회, 납부, 체납, 환급금, 납세일정 알아보기 | https://blog.gold-queen.com/entry/%EC%A7%80%EB%B0%A9%EC%84%B8%EC%9D%98-%EB%9C%BB-%EC%A2%85%EB%A5%98-%EC%A1%B0%ED%9A%8C-%EC%B2%B4%EB%82%A9-%ED%99%98%EA%B8%89%EA%B8%88-%EC%95%8C%EC%95%84%EB%B3%B4%EA%B8%B0 | 1 |

<details><summary>고유 링크 72개 목록</summary>

- https://gold-queen.com/84#google_vignette

</details>

#### (blog-4) 형식 깨진 링크(주소에 `)`·공백 포함) — 21건

| 글 제목 | 글 URL | 깨진 URL | 상태 |
|---|---|---|---:|
| 💡 2026 전기요금 지원금 총정리ㅣ복지할인·에너지바우처·소상공인 바우처 한 번… | https://blog.gold-queen.com/entry/%F0%9F%92%A1-2026-%EC%A0%84%EA%B8%B0%EC%9A%94%EA%B8%88-%EC%A7%80%EC%9B%90%EA%B8%88-%EC%B4%9D%EC%A0%95%EB%A6%AC%E3%85%A3%EB%B3%B5%EC%A7%80%ED%95%A0%EC%9D%B8%C2%B7%EC%97%90%EB%84%88%EC%A7%80%EB%B0%94%EC%9A%B0%EC%B2%98%C2%B7%EC%86%8C%EC%83%81%EA%B3%B5%EC%9D%B8-%EB%B0%94%EC%9A%B0%EC%B2%98-%ED%95%9C-%EB%B2%88%EC%97%90-%EC%8B%A0%EC%B2%AD%ED%95%98%EC%84%B8%EC%9A%94 | http://www.bokjiro.go.kr)%EB%A5%BC | None |
| 월세 20만원 지원, 이젠 끝나지 않는다! ‘청년월세상시제도’ 완전 해부 | https://blog.gold-queen.com/entry/%EC%9B%94%EC%84%B8-20%EB%A7%8C%EC%9B%90-%EC%A7%80%EC%9B%90-%EC%9D%B4%EC%A0%A0-%EB%81%9D%EB%82%98%EC%A7%80-%EC%95%8A%EB%8A%94%EB%8B%A4-%E2%80%98%EC%B2%AD%EB%85%84%EC%9B%94%EC%84%B8%EC%83%81%EC%8B%9C%EC%A0%9C%EB%8F%84%E2%80%99-%EC%99%84%EC%A0%84-%ED%95%B4%EB%B6%80 | http://www.bokjiro.go.xn--kr)-to0a/ | None |
| 췌장암 수술 후 건강한 식사, 회복을 위한 5가지 원칙 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%95%94-%EC%88%98%EC%88%A0-%ED%9B%84-%EA%B1%B4%EA%B0%95%ED%95%9C-%EC%8B%9D%EC%82%AC-%ED%9A%8C%EB%B3%B5%EC%9D%84-%EC%9C%84%ED%95%9C-5%EA%B0%80%EC%A7%80-%EC%9B%90%EC%B9%99 | http://www.kpan.or.kr/) | None |
| 경기도 중소기업 청년 노동자 지원대상 금액 온라인 신청방법 | https://blog.gold-queen.com/entry/%EA%B2%BD%EA%B8%B0%EB%8F%84-%EC%A4%91%EC%86%8C%EA%B8%B0%EC%97%85-%EC%B2%AD%EB%85%84-%EB%85%B8%EB%8F%99%EC%9E%90-%EC%A7%80%EC%9B%90%EB%8C%80%EC%83%81-%EA%B8%88%EC%95%A1-%EC%98%A8%EB%9D%BC%EC%9D%B8-%EC%8B%A0%EC%B2%AD%EB%B0%A9%EB%B2%95 | http://youth.jobaba.net) | None |
| 지방췌장 의미와 원인부터 건강검진 후 관리 방법까지 총정리 | https://blog.gold-queen.com/entry/%EC%A7%80%EB%B0%A9%EC%B7%8C%EC%9E%A5-%EC%9D%98%EB%AF%B8%EC%99%80-%EC%9B%90%EC%9D%B8%EB%B6%80%ED%84%B0-%EA%B1%B4%EA%B0%95%EA%B2%80%EC%A7%84-%ED%9B%84-%EA%B4%80%EB%A6%AC-%EB%B0%A9%EB%B2%95%EA%B9%8C%EC%A7%80-%EC%B4%9D%EC%A0%95%EB%A6%AC | https://health.kdca.go.kr) | None |
| 건강검진 췌장 위축 소견의 의미와 추가 검사 필요성 총정리 | https://blog.gold-queen.com/entry/%EA%B1%B4%EA%B0%95%EA%B2%80%EC%A7%84-%EC%B7%8C%EC%9E%A5-%EC%9C%84%EC%B6%95-%EC%86%8C%EA%B2%AC%EC%9D%98-%EC%9D%98%EB%AF%B8%EC%99%80-%EC%B6%94%EA%B0%80-%EA%B2%80%EC%82%AC-%ED%95%84%EC%9A%94%EC%84%B1-%EC%B4%9D%EC%A0%95%EB%A6%AC | https://health.kdca.go.kr) | None |
| 췌장에 좋은 음식과 최악의 식단, 췌장 건강을 지키는 5가지 법칙 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%97%90-%EC%A2%8B%EC%9D%80-%EC%9D%8C%EC%8B%9D%EA%B3%BC-%EC%B5%9C%EC%95%85%EC%9D%98-%EC%8B%9D%EB%8B%A8-%EC%B7%8C%EC%9E%A5-%EA%B1%B4%EA%B0%95%EC%9D%84-%EC%A7%80%ED%82%A4%EB%8A%94-5%EA%B0%80%EC%A7%80-%EB%B2%95%EC%B9%99 | https://health.kdca.go.kr) | None |
| 췌장질환 비타민 부족 원인과 지용성 비타민 영양관리 총정리 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%A7%88%ED%99%98-%EB%B9%84%ED%83%80%EB%AF%BC-%EB%B6%80%EC%A1%B1-%EC%9B%90%EC%9D%B8%EA%B3%BC-%EC%A7%80%EC%9A%A9%EC%84%B1-%EB%B9%84%ED%83%80%EB%AF%BC-%EC%98%81%EC%96%91%EA%B4%80%EB%A6%AC-%EC%B4%9D%EC%A0%95%EB%A6%AC | https://www.cancer.go.kr) | None |
| 지방췌장 의미와 원인부터 건강검진 후 관리 방법까지 총정리 | https://blog.gold-queen.com/entry/%EC%A7%80%EB%B0%A9%EC%B7%8C%EC%9E%A5-%EC%9D%98%EB%AF%B8%EC%99%80-%EC%9B%90%EC%9D%B8%EB%B6%80%ED%84%B0-%EA%B1%B4%EA%B0%95%EA%B2%80%EC%A7%84-%ED%9B%84-%EA%B4%80%EB%A6%AC-%EB%B0%A9%EB%B2%95%EA%B9%8C%EC%A7%80-%EC%B4%9D%EC%A0%95%EB%A6%AC | https://www.cancer.go.kr) | None |
| 건강검진 췌관 확장 소견의 의미와 원인부터 추가 정밀 검사까지 총정리 | https://blog.gold-queen.com/entry/%EA%B1%B4%EA%B0%95%EA%B2%80%EC%A7%84-%EC%B7%8C%EA%B4%80-%ED%99%95%EC%9E%A5-%EC%86%8C%EA%B2%AC%EC%9D%98-%EC%9D%98%EB%AF%B8%EC%99%80-%EC%9B%90%EC%9D%B8%EB%B6%80%ED%84%B0-%EC%B6%94%EA%B0%80-%EC%A0%95%EB%B0%80-%EA%B2%80%EC%82%AC%EA%B9%8C%EC%A7%80-%EC%B4%9D%EC%A0%95%EB%A6%AC | https://www.cancer.go.kr) | None |
| 건강검진 췌장 위축 소견의 의미와 추가 검사 필요성 총정리 | https://blog.gold-queen.com/entry/%EA%B1%B4%EA%B0%95%EA%B2%80%EC%A7%84-%EC%B7%8C%EC%9E%A5-%EC%9C%84%EC%B6%95-%EC%86%8C%EA%B2%AC%EC%9D%98-%EC%9D%98%EB%AF%B8%EC%99%80-%EC%B6%94%EA%B0%80-%EA%B2%80%EC%82%AC-%ED%95%84%EC%9A%94%EC%84%B1-%EC%B4%9D%EC%A0%95%EB%A6%AC | https://www.cancer.go.kr) | None |
| 건강검진을 받아도 췌장암을 놓칠 수 있을까요? 췌장 검사의 한계와 대처법 | https://blog.gold-queen.com/entry/%EA%B1%B4%EA%B0%95%EA%B2%80%EC%A7%84%EC%9D%84-%EB%B0%9B%EC%95%84%EB%8F%84-%EC%B7%8C%EC%9E%A5%EC%95%94%EC%9D%84-%EB%86%93%EC%B9%A0-%EC%88%98-%EC%9E%88%EC%9D%84%EA%B9%8C%EC%9A%94-%EC%B7%8C%EC%9E%A5-%EA%B2%80%EC%82%AC%EC%9D%98-%ED%95%9C%EA%B3%84%EC%99%80-%EB%8C%80%EC%B2%98%EB%B2%95 | https://www.cancer.go.kr/lay1/program/S1T211C223/cancer/view.do?cancer_seq=3389) | 500 |
| 췌장암 말기 증상, 보호자가 꼭 알아야 할 신호와 돌봄 전략 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%95%94-%EB%A7%90%EA%B8%B0-%EC%A6%9D%EC%83%81-%EB%B3%B4%ED%98%B8%EC%9E%90%EA%B0%80-%EA%BC%AD-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-%EC%8B%A0%ED%98%B8%EC%99%80-%EB%8F%8C%EB%B4%84-%EC%A0%84%EB%9E%B5 | https://www.cancer.go.kr/lay1/program/S1T211C223/cancer/view.do?cancer_seq=3397) | 500 |
| 식후 졸림 혈당 경고 신호? 단순 피로와 다른 진짜 이유 | https://blog.gold-queen.com/entry/%EC%8B%9D%ED%9B%84-%EC%A1%B8%EB%A6%BC-%ED%98%88%EB%8B%B9-%EA%B2%BD%EA%B3%A0-%EC%8B%A0%ED%98%B8-%EB%8B%A8%EC%88%9C-%ED%94%BC%EB%A1%9C%EC%99%80-%EB%8B%A4%EB%A5%B8-%EC%A7%84%EC%A7%9C-%EC%9D%B4%EC%9C%A0 | https://www.diabetes.or.kr) | None |
| 밥만 먹으면 졸린 이유 혈당 스파이크 해결법 4가지 | https://blog.gold-queen.com/entry/%EB%B0%A5%EB%A7%8C-%EB%A8%B9%EC%9C%BC%EB%A9%B4-%EC%A1%B8%EB%A6%B0-%EC%9D%B4%EC%9C%A0-%ED%98%88%EB%8B%B9-%EC%8A%A4%ED%8C%8C%EC%9D%B4%ED%81%AC-%ED%95%B4%EA%B2%B0%EB%B2%95-4%EA%B0%80%EC%A7%80 | https://www.diabetes.or.kr) | None |
| 췌장암 산정특례 신청방법과 병원비 부담 줄이는 꿀팁 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%95%94-%EC%82%B0%EC%A0%95%ED%8A%B9%EB%A1%80-%EC%8B%A0%EC%B2%AD%EB%B0%A9%EB%B2%95%EA%B3%BC-%EB%B3%91%EC%9B%90%EB%B9%84-%EB%B6%80%EB%8B%B4-%EC%A4%84%EC%9D%B4%EB%8A%94-%EA%BF%80%ED%8C%81 | https://www.fss.or.kr) | None |
| 췌장암 명의 병원 선택법과 대학병원 예약 전 필수 체크리스트 7가지 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%95%94-%EB%AA%85%EC%9D%98-%EB%B3%91%EC%9B%90-%EC%84%A0%ED%83%9D%EB%B2%95%EA%B3%BC-%EB%8C%80%ED%95%99%EB%B3%91%EC%9B%90-%EC%98%88%EC%95%BD-%EC%A0%84-%ED%95%84%EC%88%98-%EC%B2%B4%ED%81%AC%EB%A6%AC%EC%8A%A4%ED%8A%B8-7%EA%B0%80%EC%A7%80 | https://www.hira.or.kr) | None |
| 췌장암 산정특례 신청방법과 병원비 부담 줄이는 꿀팁 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%95%94-%EC%82%B0%EC%A0%95%ED%8A%B9%EB%A1%80-%EC%8B%A0%EC%B2%AD%EB%B0%A9%EB%B2%95%EA%B3%BC-%EB%B3%91%EC%9B%90%EB%B9%84-%EB%B6%80%EB%8B%B4-%EC%A4%84%EC%9D%B4%EB%8A%94-%EA%BF%80%ED%8C%81 | https://www.hira.or.kr) | None |
| 췌장에 좋은 음식과 최악의 식단, 췌장 건강을 지키는 5가지 법칙 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%97%90-%EC%A2%8B%EC%9D%80-%EC%9D%8C%EC%8B%9D%EA%B3%BC-%EC%B5%9C%EC%95%85%EC%9D%98-%EC%8B%9D%EB%8B%A8-%EC%B7%8C%EC%9E%A5-%EA%B1%B4%EA%B0%95%EC%9D%84-%EC%A7%80%ED%82%A4%EB%8A%94-5%EA%B0%80%EC%A7%80-%EB%B2%95%EC%B9%99 | https://www.kpan.or.kr) | None |
| 췌장암 산정특례 신청방법과 병원비 부담 줄이는 꿀팁 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%95%94-%EC%82%B0%EC%A0%95%ED%8A%B9%EB%A1%80-%EC%8B%A0%EC%B2%AD%EB%B0%A9%EB%B2%95%EA%B3%BC-%EB%B3%91%EC%9B%90%EB%B9%84-%EB%B6%80%EB%8B%B4-%EC%A4%84%EC%9D%B4%EB%8A%94-%EA%BF%80%ED%8C%81 | https://www.nhis.or.kr) | None |
| 췌장암 산정특례 신청방법과 병원비 부담 줄이는 꿀팁 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%95%94-%EC%82%B0%EC%A0%95%ED%8A%B9%EB%A1%80-%EC%8B%A0%EC%B2%AD%EB%B0%A9%EB%B2%95%EA%B3%BC-%EB%B3%91%EC%9B%90%EB%B9%84-%EB%B6%80%EB%8B%B4-%EC%A4%84%EC%9D%B4%EB%8A%94-%EA%BF%80%ED%8C%81 | https://www.nhis.or.kr)에서 | None |

#### (blog-5) 외부링크 HTTP 오류 — 40건

| 글 제목 | 글 URL | 외부링크 URL | 상태 | 앵커 |
|---|---|---|---:|---|
| 신한은행 최고금리 연8% 청년 처음적금 가입방법, 금리혜택, 포인트, 이자 | https://blog.gold-queen.com/entry/%EC%B5%9C%EA%B3%A0%EA%B8%88%EB%A6%AC-%EC%97%B08-1%EB%85%84%EB%A7%8C%EA%B8%B0-%EC%B2%AD%EB%85%84-%EC%B2%98%EC%9D%8C%EC%A0%81%EA%B8%88-%EA%B0%80%EC%9E%85%EB%B0%A9%EB%B2%95-%EC%9A%B0%EB%8C%80%EA%B8%88%EB%A6%AC%ED%98%9C%ED%83%9D-%ED%8F%AC%EC%9D%B8%ED%8A%B8 | https://apps.apple.com/us/app/%EC%8B%A0%ED%95%9C-%EC%8F%A0-sol-mini-%EC%8B%A0%ED%95%9C%EC%9D%80%ED%96%89-%EC%8A%A4%EB%A7%88%ED%8A%B8%ED%8F%B0%EB%B1%85%ED%82%B9/id458061594 | 404 |  |
| ⚡ 2026 전기차 보조금 총정리ㅣ전환지원금 100만원 신설·최대 680만원 받… | https://blog.gold-queen.com/entry/%E2%9A%A1-2026-%EC%A0%84%EA%B8%B0%EC%B0%A8-%EB%B3%B4%EC%A1%B0%EA%B8%88-%EC%B4%9D%EC%A0%95%EB%A6%AC%E3%85%A3%EC%A0%84%ED%99%98%EC%A7%80%EC%9B%90%EA%B8%88-100%EB%A7%8C%EC%9B%90-%EC%8B%A0%EC%84%A4%C2%B7%EC%B5%9C%EB%8C%80-680%EB%A7%8C%EC%9B%90-%EB%B0%9B%EB%8A%94-%EB%B0%A9%EB%B2%95-%EC%A7%80%EA%B8%88-%EB%B0%94%EB%A1%9C-%ED%99%95%EC%9D%B8%ED%95%98%EC%84%B8%EC%9A%94 | https://blog2.joebrostory.com/%EC%BD%9C%EB%A1%9C%EB%94%94%EC%98%A8-%EB%B2%A0%EC%9D%B4%EB%B9%84-%EB%B3%91%EC%9B%90-%EC%96%B4%EB%94%94%EB%A1%9C-%EA%B0%80%EC%95%BC-%ED%95%98%EB%82%98%EC%9D%91%EA%B8%89-%EC%8B%A0%ED%98%B8%ED%94%BC/ | 410 | Joebrostory |
| 💰 내 국민연금 수령액 얼마나 될까?ㅣ2026 인상·연금개혁·조기수령·연기연금 … | https://blog.gold-queen.com/entry/%F0%9F%92%B0-%EB%82%B4-%EA%B5%AD%EB%AF%BC%EC%97%B0%EA%B8%88-%EC%88%98%EB%A0%B9%EC%95%A1-%EC%96%BC%EB%A7%88%EB%82%98-%EB%90%A0%EA%B9%8C%E3%85%A32026-%EC%9D%B8%EC%83%81%C2%B7%EC%97%B0%EA%B8%88%EA%B0%9C%ED%98%81%C2%B7%EC%A1%B0%EA%B8%B0%EC%88%98%EB%A0%B9%C2%B7%EC%97%B0%EA%B8%B0%EC%97%B0%EA%B8%88-%EC%99%84%EC%A0%84-%EC%A0%95%EB%A6%AC | https://blog2.joebrostory.com/%EC%BD%9C%EB%A1%9C%EB%94%94%EC%98%A8-%EB%B2%A0%EC%9D%B4%EB%B9%84-%EB%B3%91%EC%9B%90-%EC%96%B4%EB%94%94%EB%A1%9C-%EA%B0%80%EC%95%BC-%ED%95%98%EB%82%98%EC%9D%91%EA%B8%89-%EC%8B%A0%ED%98%B8%ED%94%BC/ | 410 | Joebrostory |
| 💰 건강보험료 환급금 신청 안 하면 3년 후 국고로 사라집니다ㅣ2026 조회·신… | https://blog.gold-queen.com/entry/%F0%9F%92%B0-%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%EB%A3%8C-%ED%99%98%EA%B8%89%EA%B8%88-%EC%8B%A0%EC%B2%AD-%EC%95%88-%ED%95%98%EB%A9%B4-3%EB%85%84-%ED%9B%84-%EA%B5%AD%EA%B3%A0%EB%A1%9C-%EC%82%AC%EB%9D%BC%EC%A7%91%EB%8B%88%EB%8B%A4%E3%85%A32026-%EC%A1%B0%ED%9A%8C%C2%B7%EC%8B%A0%EC%B2%AD-%EC%99%84%EB%B2%BD-%EA%B0%80%EC%9D%B4%EB%93%9C | https://blog2.joebrostory.com/%EC%BD%9C%EB%A1%9C%EB%94%94%EC%98%A8-%EB%B2%A0%EC%9D%B4%EB%B9%84-%EB%B3%91%EC%9B%90-%EC%96%B4%EB%94%94%EB%A1%9C-%EA%B0%80%EC%95%BC-%ED%95%98%EB%82%98%EC%9D%91%EA%B8%89-%EC%8B%A0%ED%98%B8%ED%94%BC/ | 410 | Joebrostory |
| 💡 2026 전기요금 지원금 총정리ㅣ복지할인·에너지바우처·소상공인 바우처 한 번… | https://blog.gold-queen.com/entry/%F0%9F%92%A1-2026-%EC%A0%84%EA%B8%B0%EC%9A%94%EA%B8%88-%EC%A7%80%EC%9B%90%EA%B8%88-%EC%B4%9D%EC%A0%95%EB%A6%AC%E3%85%A3%EB%B3%B5%EC%A7%80%ED%95%A0%EC%9D%B8%C2%B7%EC%97%90%EB%84%88%EC%A7%80%EB%B0%94%EC%9A%B0%EC%B2%98%C2%B7%EC%86%8C%EC%83%81%EA%B3%B5%EC%9D%B8-%EB%B0%94%EC%9A%B0%EC%B2%98-%ED%95%9C-%EB%B2%88%EC%97%90-%EC%8B%A0%EC%B2%AD%ED%95%98%EC%84%B8%EC%9A%94 | https://blog2.joebrostory.com/%EC%BD%9C%EB%A1%9C%EB%94%94%EC%98%A8-%EB%B2%A0%EC%9D%B4%EB%B9%84-%EB%B3%91%EC%9B%90-%EC%96%B4%EB%94%94%EB%A1%9C-%EA%B0%80%EC%95%BC-%ED%95%98%EB%82%98%EC%9D%91%EA%B8%89-%EC%8B%A0%ED%98%B8%ED%94%BC/ | 410 | Joebrostory |
| 🌸 봄 다이어트, 이번엔 진짜 성공한다! 제철 식재료로 만드는 봄 다이어트 식단… | https://blog.gold-queen.com/entry/%F0%9F%8C%B8-%EB%B4%84-%EB%8B%A4%EC%9D%B4%EC%96%B4%ED%8A%B8-%EC%9D%B4%EB%B2%88%EC%97%94-%EC%A7%84%EC%A7%9C-%EC%84%B1%EA%B3%B5%ED%95%9C%EB%8B%A4-%EC%A0%9C%EC%B2%A0-%EC%8B%9D%EC%9E%AC%EB%A3%8C%EB%A1%9C-%EB%A7%8C%EB%93%9C%EB%8A%94-%EB%B4%84-%EB%8B%A4%EC%9D%B4%EC%96%B4%ED%8A%B8-%EC%8B%9D%EB%8B%A8-%EC%99%84%EB%B2%BD-%EA%B0%80%EC%9D%B4%EB%93%9C-%E3%80%902026-%EC%B5%9C%EC%8B%A0%ED%8C%90%E3%80%91 | https://blog2.joebrostory.com/%EC%BD%9C%EB%A1%9C%EB%94%94%EC%98%A8-%EB%B2%A0%EC%9D%B4%EB%B9%84-%EB%B3%91%EC%9B%90-%EC%96%B4%EB%94%94%EB%A1%9C-%EA%B0%80%EC%95%BC-%ED%95%98%EB%82%98%EC%9D%91%EA%B8%89-%EC%8B%A0%ED%98%B8%ED%94%BC/ | 410 | Joebrostory |
| 청년전용 버팀목 전세자금 대출 금리, 조건, 신청, 상환, 혜택까지 모든 것 완… | https://blog.gold-queen.com/entry/%EC%B2%AD%EB%85%84%EC%A0%84%EC%9A%A9-%EB%B2%84%ED%8C%80%EB%AA%A9-%EC%A0%84%EC%84%B8%EC%9E%90%EA%B8%88-%EB%8C%80%EC%B6%9C-%EA%B8%88%EB%A6%AC-%EC%A1%B0%EA%B1%B4-%EC%8B%A0%EC%B2%AD-%EC%83%81%ED%99%98-%ED%98%9C%ED%83%9D%EA%B9%8C%EC%A7%80-%EB%AA%A8%EB%93%A0-%EA%B2%83-%EC%99%84%EB%B2%BD-%EB%B6%84%EC%84%9D-%EA%B0%80%EC%9D%B4%EB%93%9C-%EC%B2%AD%EB%85%84-%EC%84%B8%EB%8C%80%EC%A3%BC%EB%9D%BC%EB%A9%B4-%EB%86%93%EC%B9%98%EC%A7%80-%EB%A7%88%EC%84%B8%EC%9A%94 | https://enhuf.molit.go.kr/index.jsp | 406 |  |
| 2024년 7월 19일 출생통보제와 보호출산제 시행 : 아동의 권리 보호를 위한… | https://blog.gold-queen.com/entry/%EC%B6%9C%EC%83%9D%ED%86%B5%EB%B3%B4%EC%A0%9C%EC%99%80-%EB%B3%B4%ED%98%B8%EC%B6%9C%EC%82%B0%EC%A0%9C-%EC%95%84%EB%8F%99%EC%9D%98-%EA%B6%8C%EB%A6%AC-%EB%B3%B4%ED%98%B8%EB%A5%BC-%EC%9C%84%ED%95%9C-%EC%83%88%EB%A1%9C%EC%9A%B4-%EC%8B%9C%EC%9E%91 | https://gold-queen.tistory.com/entry/2024%EB%85%84-7%EC%9B%94%EB%B6%80%ED%84%B0-%EB%8B%AC%EB%9D%BC%EC%A7%80%EB%8A%94-%EC%A0%95%EC%B1%85%EB%93%A4%EC%9D%84-%ED%99%95%EC%9D%B8%ED%95%98%EC%9E%90★ | 404 | 자세히 알아보기 |
| ⚡ 2026 전기차 보조금 총정리ㅣ전환지원금 100만원 신설·최대 680만원 받… | https://blog.gold-queen.com/entry/%E2%9A%A1-2026-%EC%A0%84%EA%B8%B0%EC%B0%A8-%EB%B3%B4%EC%A1%B0%EA%B8%88-%EC%B4%9D%EC%A0%95%EB%A6%AC%E3%85%A3%EC%A0%84%ED%99%98%EC%A7%80%EC%9B%90%EA%B8%88-100%EB%A7%8C%EC%9B%90-%EC%8B%A0%EC%84%A4%C2%B7%EC%B5%9C%EB%8C%80-680%EB%A7%8C%EC%9B%90-%EB%B0%9B%EB%8A%94-%EB%B0%A9%EB%B2%95-%EC%A7%80%EA%B8%88-%EB%B0%94%EB%A1%9C-%ED%99%95%EC%9D%B8%ED%95%98%EC%84%B8%EC%9A%94 | https://medicine.yonsei.ac.kr/health/encyclopedia/disease/system.do?mode=view&articleNo=65520&title=%EB%A1%9C%ED%83%80%EB%B0%94%EC%9D%B4%EB%9F%AC%EC%8A%A4%EC%9E%A5%EC%97%BC+Rotavirus+enteritis | 404 | Yonsei |
| 💰 건강보험료 환급금 신청 안 하면 3년 후 국고로 사라집니다ㅣ2026 조회·신… | https://blog.gold-queen.com/entry/%F0%9F%92%B0-%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%EB%A3%8C-%ED%99%98%EA%B8%89%EA%B8%88-%EC%8B%A0%EC%B2%AD-%EC%95%88-%ED%95%98%EB%A9%B4-3%EB%85%84-%ED%9B%84-%EA%B5%AD%EA%B3%A0%EB%A1%9C-%EC%82%AC%EB%9D%BC%EC%A7%91%EB%8B%88%EB%8B%A4%E3%85%A32026-%EC%A1%B0%ED%9A%8C%C2%B7%EC%8B%A0%EC%B2%AD-%EC%99%84%EB%B2%BD-%EA%B0%80%EC%9D%B4%EB%93%9C | https://medicine.yonsei.ac.kr/health/encyclopedia/disease/system.do?mode=view&articleNo=65520&title=%EB%A1%9C%ED%83%80%EB%B0%94%EC%9D%B4%EB%9F%AC%EC%8A%A4%EC%9E%A5%EC%97%BC+Rotavirus+enteritis | 404 | Yonsei |
| 🌸 봄 다이어트, 이번엔 진짜 성공한다! 제철 식재료로 만드는 봄 다이어트 식단… | https://blog.gold-queen.com/entry/%F0%9F%8C%B8-%EB%B4%84-%EB%8B%A4%EC%9D%B4%EC%96%B4%ED%8A%B8-%EC%9D%B4%EB%B2%88%EC%97%94-%EC%A7%84%EC%A7%9C-%EC%84%B1%EA%B3%B5%ED%95%9C%EB%8B%A4-%EC%A0%9C%EC%B2%A0-%EC%8B%9D%EC%9E%AC%EB%A3%8C%EB%A1%9C-%EB%A7%8C%EB%93%9C%EB%8A%94-%EB%B4%84-%EB%8B%A4%EC%9D%B4%EC%96%B4%ED%8A%B8-%EC%8B%9D%EB%8B%A8-%EC%99%84%EB%B2%BD-%EA%B0%80%EC%9D%B4%EB%93%9C-%E3%80%902026-%EC%B5%9C%EC%8B%A0%ED%8C%90%E3%80%91 | https://medicine.yonsei.ac.kr/health/encyclopedia/disease/system.do?mode=view&articleNo=65520&title=%EB%A1%9C%ED%83%80%EB%B0%94%EC%9D%B4%EB%9F%AC%EC%8A%A4%EC%9E%A5%EC%97%BC+Rotavirus+enteritis | 404 | Yonsei |
| 🌿 봄만 되면 왜 이렇게 피곤할까? 춘곤증 이기는 봄철 피로 회복 음식 BEST… | https://blog.gold-queen.com/entry/%F0%9F%8C%BF-%EB%B4%84%EB%A7%8C-%EB%90%98%EB%A9%B4-%EC%99%9C-%EC%9D%B4%EB%A0%87%EA%B2%8C-%ED%94%BC%EA%B3%A4%ED%95%A0%EA%B9%8C-%EC%B6%98%EA%B3%A4%EC%A6%9D-%EC%9D%B4%EA%B8%B0%EB%8A%94-%EB%B4%84%EC%B2%A0-%ED%94%BC%EB%A1%9C-%ED%9A%8C%EB%B3%B5-%EC%9D%8C%EC%8B%9D-BEST-8-%E3%80%902026-%EC%B5%9C%EC%8B%A0%ED%8C%90%E3%80%91 | https://medicine.yonsei.ac.kr/health/encyclopedia/disease/system.do?mode=view&articleNo=65520&title=%EB%A1%9C%ED%83%80%EB%B0%94%EC%9D%B4%EB%9F%AC%EC%8A%A4%EC%9E%A5%EC%97%BC+Rotavirus+enteritis | 404 | Yonsei |
| 청년전용 주거안정월세대출 대상조회 금리 신청방법 | https://blog.gold-queen.com/entry/%EC%B2%AD%EB%85%84%EC%A0%84%EC%9A%A9-%EC%A3%BC%EA%B1%B0%EC%95%88%EC%A0%95%EC%9B%94%EC%84%B8%EB%8C%80%EC%B6%9C-%EB%8C%80%EC%83%81%EC%A1%B0%ED%9A%8C-%EA%B8%88%EB%A6%AC-%EC%8B%A0%EC%B2%AD%EB%B0%A9%EB%B2%95 | https://nhuf.molit.go.kr/FP/FP05/FP0502/FP05020201.jsp | 406 |  |
| 청년전용 버팀목 전세자금 대출 금리, 조건, 신청, 상환, 혜택까지 모든 것 완… | https://blog.gold-queen.com/entry/%EC%B2%AD%EB%85%84%EC%A0%84%EC%9A%A9-%EB%B2%84%ED%8C%80%EB%AA%A9-%EC%A0%84%EC%84%B8%EC%9E%90%EA%B8%88-%EB%8C%80%EC%B6%9C-%EA%B8%88%EB%A6%AC-%EC%A1%B0%EA%B1%B4-%EC%8B%A0%EC%B2%AD-%EC%83%81%ED%99%98-%ED%98%9C%ED%83%9D%EA%B9%8C%EC%A7%80-%EB%AA%A8%EB%93%A0-%EA%B2%83-%EC%99%84%EB%B2%BD-%EB%B6%84%EC%84%9D-%EA%B0%80%EC%9D%B4%EB%93%9C-%EC%B2%AD%EB%85%84-%EC%84%B8%EB%8C%80%EC%A3%BC%EB%9D%BC%EB%A9%B4-%EB%86%93%EC%B9%98%EC%A7%80-%EB%A7%88%EC%84%B8%EC%9A%94 | https://nhuf.molit.go.kr/FP/FP05/FP0502/FP05020301.jsp | 406 |  |
| 청년전용 버팀목 전세자금 대출 금리, 조건, 신청, 상환, 혜택까지 모든 것 완… | https://blog.gold-queen.com/entry/%EC%B2%AD%EB%85%84%EC%A0%84%EC%9A%A9-%EB%B2%84%ED%8C%80%EB%AA%A9-%EC%A0%84%EC%84%B8%EC%9E%90%EA%B8%88-%EB%8C%80%EC%B6%9C-%EA%B8%88%EB%A6%AC-%EC%A1%B0%EA%B1%B4-%EC%8B%A0%EC%B2%AD-%EC%83%81%ED%99%98-%ED%98%9C%ED%83%9D%EA%B9%8C%EC%A7%80-%EB%AA%A8%EB%93%A0-%EA%B2%83-%EC%99%84%EB%B2%BD-%EB%B6%84%EC%84%9D-%EA%B0%80%EC%9D%B4%EB%93%9C-%EC%B2%AD%EB%85%84-%EC%84%B8%EB%8C%80%EC%A3%BC%EB%9D%BC%EB%A9%B4-%EB%86%93%EC%B9%98%EC%A7%80-%EB%A7%88%EC%84%B8%EC%9A%94 | https://nhuf.molit.go.kr/FP/FP08/FP0801/FP08010101.jsp | 406 |  |
| 📝병원 가야 할까, 집에서 쉬어야 할까? – 장염 가정 간호 & 병원 방문 기준 | https://blog.gold-queen.com/entry/%F0%9F%93%9D%EB%B3%91%EC%9B%90-%EA%B0%80%EC%95%BC-%ED%95%A0%EA%B9%8C-%EC%A7%91%EC%97%90%EC%84%9C-%EC%89%AC%EC%96%B4%EC%95%BC-%ED%95%A0%EA%B9%8C-%E2%80%93-%EC%9E%A5%EC%97%BC-%EA%B0%80%EC%A0%95-%EA%B0%84%ED%98%B8-%EB%B3%91%EC%9B%90-%EB%B0%A9%EB%AC%B8-%EA%B8%B0%EC%A4%80 | https://nypi.re.kr/egentouch-asset/10430/contents/6995754 | 404 | Nypi |
| 페달 블랙박스 구매 바로가기, 운전자 필수 아이템, 자동차 급발진 사고 증명, … | https://blog.gold-queen.com/entry/%EC%9A%B4%EC%A0%84%EC%9E%90%EC%9D%98-%ED%95%84%EC%88%98-%EC%95%84%EC%9D%B4%ED%85%9C-%EA%B8%89%EB%B0%9C%EC%A7%84-%EC%82%AC%EA%B3%A0-%EC%A6%9D%EB%AA%85-%EA%B1%B1%EC%A0%95-%EB%81%9D-%ED%8E%98%EB%8B%AC-%EB%B8%94%EB%9E%99%EB%B0%95%EC%8A%A4-%EA%B5%AC%EB%A7%A4-%EC%84%A4%EC%B9%98-%EC%82%AC%EC%9A%A9%EB%B2%95-%EC%9E%A5%EC%A0%90-%EA%B5%AC%EB%A7%A4%EC%A0%84-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-%EB%AA%A8%EB%93%A0%EA%B2%83 | https://search.11st.co.kr/pc/total-search?kwd=%25ED%258E%2598%25EB%258B%25AC%25EB%25B8%2594%25EB%259E%2599%25EB%25B0%2595%25EC%258A%25A4&tabId=TOTAL_SEARCH | 520 |  |
| (1+1)2024 희망두배 청년통장-신청자격, 방법, 기간, 제출서류, 중복가입 | https://blog.gold-queen.com/entry/2024-%ED%9D%AC%EB%A7%9D%EB%91%90%EB%B0%B0-%EC%B2%AD%EB%85%84%ED%86%B5%EC%9E%A5-%EC%8B%A0%EC%B2%AD%EC%9E%90%EA%B2%A9-%EB%B0%A9%EB%B2%95-%EA%B8%B0%EA%B0%84-%EC%A0%9C%EC%B6%9C%EC%84%9C%EB%A5%98-%EC%A4%91%EB%B3%B5%EA%B0%80%EC%9E%85 | https://total.comwel.or.kr | 400 | ▶고용산재보험 자격이력 내역서 바로가기◀ |
| 췌장암 1기 생존율은 얼마나 될까? 병기별 치료와 예후의 모든 것 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%95%94-1%EA%B8%B0-%EC%83%9D%EC%A1%B4%EC%9C%A8%EC%9D%80-%EC%96%BC%EB%A7%88%EB%82%98-%EB%90%A0%EA%B9%8C-%EB%B3%91%EA%B8%B0%EB%B3%84-%EC%B9%98%EB%A3%8C%EC%99%80-%EC%98%88%ED%9B%84%EC%9D%98-%EB%AA%A8%EB%93%A0-%EA%B2%83 | https://www.cancer.go.kr/lay1/program/S1T211C223/cancer/view.do?cancer_seq=3397 | 500 | https://www.cancer.go.kr/la… |
| 췌장암 검진은 가능할까? 건강검진에서 발견이 어려운 진짜 이유와 검사 방법 총정리 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%95%94-%EA%B2%80%EC%A7%84%EC%9D%80-%EA%B0%80%EB%8A%A5%ED%95%A0%EA%B9%8C-%EA%B1%B4%EA%B0%95%EA%B2%80%EC%A7%84%EC%97%90%EC%84%9C-%EB%B0%9C%EA%B2%AC%EC%9D%B4-%EC%96%B4%EB%A0%A4%EC%9A%B4-%EC%A7%84%EC%A7%9C-%EC%9D%B4%EC%9C%A0%EC%99%80-%EA%B2%80%EC%82%AC-%EB%B0%A9%EB%B2%95-%EC%B4%9D%EC%A0%95%EB%A6%AC | https://www.cancer.go.kr/lay1/program/S1T211C223/cancer/view.do?cancer_seq=3397 | 500 | https://www.cancer.go.kr/la… |
| 췌장염과 췌장암의 관계, 급성·만성 환자가 꼭 알아야 할 예방 지침 | https://blog.gold-queen.com/entry/%EC%B7%8C%EC%9E%A5%EC%97%BC%EA%B3%BC-%EC%B7%8C%EC%9E%A5%EC%95%94%EC%9D%98-%EA%B4%80%EA%B3%84-%EA%B8%89%EC%84%B1%C2%B7%EB%A7%8C%EC%84%B1-%ED%99%98%EC%9E%90%EA%B0%80-%EA%BC%AD-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-%EC%98%88%EB%B0%A9-%EC%A7%80%EC%B9%A8 | https://www.cancer.gov/types/pancreatic/patient/pancreatic-prevention-pdq | 404 | https://www.cancer.gov/type… |
| 자연휴양림-숲나들e 바로가기(휴가지,추천,예약,캠핑장,지역별,요금,이벤트) | https://blog.gold-queen.com/entry/%ED%9C%B4%EA%B0%80%EB%95%90-%EC%9E%90%EC%97%B0%ED%9C%B4%EC%96%91%EB%A6%BC-%EC%88%B2%EB%82%98%EB%93%A4e%EC%B6%94%EC%B2%9C%EC%98%88%EC%95%BD%EC%BA%A0%ED%95%91%EC%9E%A5%EC%A7%80%EC%97%AD%EB%B3%84%EC%9A%94%EA%B8%88%EA%B5%AC%EB%B6%84 | https://www.foresttrip.go.kr/pot/cc/ca/insertCvappSntnRgstnView.do?hmpgId=FRIP&menuId=005004002&bbrssMsterId=BBRSSMSTER_00000003 | 401 |  |
| 자연휴양림-숲나들e 바로가기(휴가지,추천,예약,캠핑장,지역별,요금,이벤트) | https://blog.gold-queen.com/entry/%ED%9C%B4%EA%B0%80%EB%95%90-%EC%9E%90%EC%97%B0%ED%9C%B4%EC%96%91%EB%A6%BC-%EC%88%B2%EB%82%98%EB%93%A4e%EC%B6%94%EC%B2%9C%EC%98%88%EC%95%BD%EC%BA%A0%ED%95%91%EC%9E%A5%EC%A7%80%EC%97%AD%EB%B3%84%EC%9A%94%EA%B8%88%EA%B5%AC%EB%B6%84 | https://www.foresttrip.go.kr/rep/cndtl/cndtlRsrvtMain.do?type=Main&infoFlag=Main&hmpgId=FRIP&menuId=001002001 | 401 |  |
| 자연휴양림-숲나들e 바로가기(휴가지,추천,예약,캠핑장,지역별,요금,이벤트) | https://blog.gold-queen.com/entry/%ED%9C%B4%EA%B0%80%EB%95%90-%EC%9E%90%EC%97%B0%ED%9C%B4%EC%96%91%EB%A6%BC-%EC%88%B2%EB%82%98%EB%93%A4e%EC%B6%94%EC%B2%9C%EC%98%88%EC%95%BD%EC%BA%A0%ED%95%91%EC%9E%A5%EC%A7%80%EC%97%AD%EB%B3%84%EC%9A%94%EA%B8%88%EA%B5%AC%EB%B6%84 | https://www.foresttrip.go.kr/rep/or/sssn/initPrgrmRsrvt.do?hmpgId=FRIP&menuId=001005 | 401 |  |
| 자연휴양림-숲나들e 바로가기(휴가지,추천,예약,캠핑장,지역별,요금,이벤트) | https://blog.gold-queen.com/entry/%ED%9C%B4%EA%B0%80%EB%95%90-%EC%9E%90%EC%97%B0%ED%9C%B4%EC%96%91%EB%A6%BC-%EC%88%B2%EB%82%98%EB%93%A4e%EC%B6%94%EC%B2%9C%EC%98%88%EC%95%BD%EC%BA%A0%ED%95%91%EC%9E%A5%EC%A7%80%EC%97%AD%EB%B3%84%EC%9A%94%EA%B8%88%EA%B5%AC%EB%B6%84 | https://www.foresttrip.go.kr/rep/or/sssn/monthRsrvtStatus.do?hmpgId=FRIP&menuId=001004 | 401 |  |
| [2026 최신] 목에 이물감, 가슴 타는 통증? 역류성 식도염 완화 방법 5가… | https://blog.gold-queen.com/entry/2026-%EC%B5%9C%EC%8B%A0-%EB%AA%A9%EC%97%90-%EC%9D%B4%EB%AC%BC%EA%B0%90-%EA%B0%80%EC%8A%B4-%ED%83%80%EB%8A%94-%ED%86%B5%EC%A6%9D-%EC%97%AD%EB%A5%98%EC%84%B1-%EC%8B%9D%EB%8F%84%EC%97%BC-%EC%99%84%ED%99%94-%EB%B0%A9%EB%B2%95-5%EA%B0%80%EC%A7%80%EC%99%80-%EC%83%9D%ED%99%9C-%EC%88%98%EC%B9%99 | https://www.health.harvard.edu/topics/acid-reflux | 404 | https://www.health.harvard.… |
| 표적항암약물치료 2탄 카티(CAR-T) 개념, 방법, 원리 | https://blog.gold-queen.com/entry/%ED%91%9C%EC%A0%81%ED%95%AD%EC%95%94%EC%95%BD%EB%AC%BC%EC%B9%98%EB%A3%8C-2%ED%83%84-%EC%B9%B4%ED%8B%B0CAR-T-%EA%B0%9C%EB%85%90-%EB%B0%A9%EB%B2%95-%EC%9B%90%EB%A6%AC | https://www.health.kr/Menu.PharmReview/_uploadfiles/CAR-T%EC%84%B8%ED%8F%AC%20%EC%B9%98%EB%A3%8C%EC%A0%9C.pdf | 404 | 약학정보원 자료 확인하기 |
| 💰 내 국민연금 수령액 얼마나 될까?ㅣ2026 인상·연금개혁·조기수령·연기연금 … | https://blog.gold-queen.com/entry/%F0%9F%92%B0-%EB%82%B4-%EA%B5%AD%EB%AF%BC%EC%97%B0%EA%B8%88-%EC%88%98%EB%A0%B9%EC%95%A1-%EC%96%BC%EB%A7%88%EB%82%98-%EB%90%A0%EA%B9%8C%E3%85%A32026-%EC%9D%B8%EC%83%81%C2%B7%EC%97%B0%EA%B8%88%EA%B0%9C%ED%98%81%C2%B7%EC%A1%B0%EA%B8%B0%EC%88%98%EB%A0%B9%C2%B7%EC%97%B0%EA%B8%B0%EC%97%B0%EA%B8%88-%EC%99%84%EC%A0%84-%EC%A0%95%EB%A6%AC | https://www.jbuh.co.kr/cuh/children/program/board/?cmd=view&code=child_1003&page=1&no=37758 | 400 | Jbuh |
| 💰 건강보험료 환급금 신청 안 하면 3년 후 국고로 사라집니다ㅣ2026 조회·신… | https://blog.gold-queen.com/entry/%F0%9F%92%B0-%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%EB%A3%8C-%ED%99%98%EA%B8%89%EA%B8%88-%EC%8B%A0%EC%B2%AD-%EC%95%88-%ED%95%98%EB%A9%B4-3%EB%85%84-%ED%9B%84-%EA%B5%AD%EA%B3%A0%EB%A1%9C-%EC%82%AC%EB%9D%BC%EC%A7%91%EB%8B%88%EB%8B%A4%E3%85%A32026-%EC%A1%B0%ED%9A%8C%C2%B7%EC%8B%A0%EC%B2%AD-%EC%99%84%EB%B2%BD-%EA%B0%80%EC%9D%B4%EB%93%9C | https://www.jbuh.co.kr/cuh/children/program/board/?cmd=view&code=child_1003&page=1&no=37758 | 400 | Jbuh |
| 🌸 봄 다이어트, 이번엔 진짜 성공한다! 제철 식재료로 만드는 봄 다이어트 식단… | https://blog.gold-queen.com/entry/%F0%9F%8C%B8-%EB%B4%84-%EB%8B%A4%EC%9D%B4%EC%96%B4%ED%8A%B8-%EC%9D%B4%EB%B2%88%EC%97%94-%EC%A7%84%EC%A7%9C-%EC%84%B1%EA%B3%B5%ED%95%9C%EB%8B%A4-%EC%A0%9C%EC%B2%A0-%EC%8B%9D%EC%9E%AC%EB%A3%8C%EB%A1%9C-%EB%A7%8C%EB%93%9C%EB%8A%94-%EB%B4%84-%EB%8B%A4%EC%9D%B4%EC%96%B4%ED%8A%B8-%EC%8B%9D%EB%8B%A8-%EC%99%84%EB%B2%BD-%EA%B0%80%EC%9D%B4%EB%93%9C-%E3%80%902026-%EC%B5%9C%EC%8B%A0%ED%8C%90%E3%80%91 | https://www.jbuh.co.kr/cuh/children/program/board/?cmd=view&code=child_1003&page=1&no=37758 | 400 | Jbuh |
| 🌿 봄만 되면 왜 이렇게 피곤할까? 춘곤증 이기는 봄철 피로 회복 음식 BEST… | https://blog.gold-queen.com/entry/%F0%9F%8C%BF-%EB%B4%84%EB%A7%8C-%EB%90%98%EB%A9%B4-%EC%99%9C-%EC%9D%B4%EB%A0%87%EA%B2%8C-%ED%94%BC%EA%B3%A4%ED%95%A0%EA%B9%8C-%EC%B6%98%EA%B3%A4%EC%A6%9D-%EC%9D%B4%EA%B8%B0%EB%8A%94-%EB%B4%84%EC%B2%A0-%ED%94%BC%EB%A1%9C-%ED%9A%8C%EB%B3%B5-%EC%9D%8C%EC%8B%9D-BEST-8-%E3%80%902026-%EC%B5%9C%EC%8B%A0%ED%8C%90%E3%80%91 | https://www.jbuh.co.kr/cuh/children/program/board/?cmd=view&code=child_1003&page=1&no=37758 | 400 | Jbuh |
| 📝새학기마다 반복되는 장염, 이제는 막자! – 예방법 & 위생 수칙 완벽 정리 | https://blog.gold-queen.com/entry/%F0%9F%93%9D%EC%83%88%ED%95%99%EA%B8%B0%EB%A7%88%EB%8B%A4-%EB%B0%98%EB%B3%B5%EB%90%98%EB%8A%94-%EC%9E%A5%EC%97%BC-%EC%9D%B4%EC%A0%9C%EB%8A%94-%EB%A7%89%EC%9E%90-%E2%80%93-%EC%98%88%EB%B0%A9%EB%B2%95-%EC%9C%84%EC%83%9D-%EC%88%98%EC%B9%99-%EC%99%84%EB%B2%BD-%EC%A0%95%EB%A6%AC | https://www.jbuh.co.kr/cuh/children/program/board/?cmd=view&code=child_1003&page=1&no=37758 | 400 | Jbuh |
| 우리 아이 배가 아프다고 해요 – 새학기 장염, 초기 증상 구별법 | https://blog.gold-queen.com/entry/%EC%9A%B0%EB%A6%AC-%EC%95%84%EC%9D%B4-%EB%B0%B0%EA%B0%80-%EC%95%84%ED%94%84%EB%8B%A4%EA%B3%A0-%ED%95%B4%EC%9A%94-%E2%80%93-%EC%83%88%ED%95%99%EA%B8%B0-%EC%9E%A5%EC%97%BC-%EC%B4%88%EA%B8%B0-%EC%A6%9D%EC%83%81-%EA%B5%AC%EB%B3%84%EB%B2%95 | https://www.jbuh.co.kr/cuh/children/program/board/?cmd=view&code=child_1003&page=1&no=37758 | 400 | Jbuh |
| 🌸 봄 다이어트, 이번엔 진짜 성공한다! 제철 식재료로 만드는 봄 다이어트 식단… | https://blog.gold-queen.com/entry/%F0%9F%8C%B8-%EB%B4%84-%EB%8B%A4%EC%9D%B4%EC%96%B4%ED%8A%B8-%EC%9D%B4%EB%B2%88%EC%97%94-%EC%A7%84%EC%A7%9C-%EC%84%B1%EA%B3%B5%ED%95%9C%EB%8B%A4-%EC%A0%9C%EC%B2%A0-%EC%8B%9D%EC%9E%AC%EB%A3%8C%EB%A1%9C-%EB%A7%8C%EB%93%9C%EB%8A%94-%EB%B4%84-%EB%8B%A4%EC%9D%B4%EC%96%B4%ED%8A%B8-%EC%8B%9D%EB%8B%A8-%EC%99%84%EB%B2%BD-%EA%B0%80%EC%9D%B4%EB%93%9C-%E3%80%902026-%EC%B5%9C%EC%8B%A0%ED%8C%90%E3%80%91 | https://www.koreatownnews.com/bbs/board.php?bo_table=news_life&wr_id=185&sca=%EA%B5%90%EC%9C%A1 | 404 | Koreatownnews |
| 디지털 관광주민증 발급방법, 할인, 여행 혜택, 여행비용 절약 활용법 | https://blog.gold-queen.com/entry/%EB%94%94%EC%A7%80%ED%84%B8-%EA%B4%80%EA%B4%91%EC%A3%BC%EB%AF%BC%EC%A6%9D-%EB%B0%9C%EA%B8%89%EB%B0%A9%EB%B2%95-%ED%95%A0%EC%9D%B8-%EC%97%AC%ED%96%89-%ED%98%9C%ED%83%9D-%EC%97%AC%ED%96%89%EB%B9%84%EC%9A%A9-%EC%A0%88%EC%95%BD-%ED%99%9C%EC%9A%A9%EB%B2%95 | https://www.letskorail.com/ebizcom/event/tourist/EbizcomEvtTourWcus06701_detail.do?searchKeyword2=270 | 404 |  |
| 열차 도착시간, 이제는 실시간으로 확인하세요! 더 이상 열차 지연으로 인한 스트… | https://blog.gold-queen.com/entry/%EC%97%B4%EC%B0%A8-%EB%8F%84%EC%B0%A9%EC%8B%9C%EA%B0%84-%EC%9D%B4%EC%A0%9C%EB%8A%94-%EC%8B%A4%EC%8B%9C%EA%B0%84%EC%9C%BC%EB%A1%9C-%ED%99%95%EC%9D%B8%ED%95%98%EC%84%B8%EC%9A%94-%EB%8D%94-%EC%9D%B4%EC%83%81-%EC%97%B4%EC%B0%A8-%EC%A7%80%EC%97%B0%EC%9C%BC%EB%A1%9C-%EC%9D%B8%ED%95%9C-%EC%8A%A4%ED%8A%B8%EB%A0%88%EC%8A%A4%EB%8A%94-%EC%97%86%EB%8B%A4 | https://www.letskorail.com/ebizprd/prdMain.do | 404 | 한국철도공사 홈페이지 레츠코레일 바로가기 |
| 🩺“잇몸치료, 미루면 치아까지 잃습니다” | https://blog.gold-queen.com/entry/%F0%9F%A9%BA%E2%80%9C%EC%9E%87%EB%AA%B8%EC%B9%98%EB%A3%8C-%EB%AF%B8%EB%A3%A8%EB%A9%B4-%EC%B9%98%EC%95%84%EA%B9%8C%EC%A7%80-%EC%9E%83%EC%8A%B5%EB%8B%88%EB%8B%A4%E2%80%9D | https://www.nhis.or.kr/magazin/mobile/201502/sub02_02.html | 404 | 국민건강보험공단 구강검진 안내 |
| 에어컨 청소 비용, 방법,  문의, 무료견적, 비교하기 | https://blog.gold-queen.com/entry/%EC%97%90%EC%96%B4%EC%BB%A8-%EC%B2%AD%EC%86%8C-%EB%B9%84%EC%9A%A9-%EB%B0%A9%EB%B2%95-%EB%AC%B8%EC%9D%98-%EB%AC%B4%EB%A3%8C%EA%B2%AC%EC%A0%81-%EB%B9%84%EA%B5%90%ED%95%98%EA%B8%B0 | https://www.samsungsvc.co.kr/info/maintenance | 502 |  |
| 굿즈 맛집 스타벅스와 NCT가 손을 잡았다요 : 특별한 콜라보와 한정판 메뉴에 … | https://blog.gold-queen.com/entry/%EA%B5%BF%EC%A6%88-%EB%A7%9B%EC%A7%91-%EC%8A%A4%ED%83%80%EB%B2%85%EC%8A%A4%EC%99%80-NCT%EA%B0%80-%EC%86%90%EC%9D%84-%EC%9E%A1%EC%95%98%EB%8B%A4%EC%9A%94-%ED%8A%B9%EB%B3%84%ED%95%9C-%EC%BD%9C%EB%9D%BC%EB%B3%B4%EC%99%80-%ED%95%9C%EC%A0%95%ED%8C%90-%EB%A9%94%EB%89%B4%EC%97%90-%EA%B5%BF%EC%A6%88-%EA%B9%8C%EC%A7%80 | https://www.shinsegaegroupnewsroom.com/130374/ | 404 |  |
| 마이배터리 서비스 : 안전한 전기차 운행의 필수 조건, 배터리 관리 전기차 운전… | https://blog.gold-queen.com/entry/%EB%A7%88%EC%9D%B4%EB%B0%B0%ED%84%B0%EB%A6%AC-%EC%84%9C%EB%B9%84%EC%8A%A4-%EC%95%88%EC%A0%84%ED%95%9C-%EC%A0%84%EA%B8%B0%EC%B0%A8-%EC%9A%B4%ED%96%89%EC%9D%98-%ED%95%84%EC%88%98-%EC%A1%B0%EA%B1%B4-%EB%B0%B0%ED%84%B0%EB%A6%AC-%EA%B4%80%EB%A6%AC-%EC%A0%84%EA%B8%B0%EC%B0%A8-%EC%9A%B4%EC%A0%84%EC%9E%90%EB%A5%BC-%EC%9C%84%ED%95%9C-%ED%95%84%EC%88%98-%EA%B0%80%EC%9D%B4%EB%93%9C%ED%95%9C%EA%B5%AD%EA%B5%90%ED%86%B5%EC%95%88%EC%A0%84%EA%B3%B5%EB%8B%A8 | https://www.volkswagen.co.kr/ko/Battery.html | 404 | 폭스바겐 전기차 차종별 배터리 제조사 현황 바로가기 |

#### (blog-6) 외부링크 접속 불가(연결실패·타임아웃) — 113건 · 고유 URL 77개 (확인 필요)

| 외부링크 URL | 오류 | 등장 글 수 |
|---|---|---:|
| https://www.pancreas.or.kr | 연결실패 | 10 |
| https://www.kpan.or.kr | 연결실패 | 8 |
| https://nip.kdca.go.kr | 연결실패 | 4 |
| https://www.gi.or.kr | 연결실패 | 4 |
| https://www.igastro.or.kr | 연결실패 | 4 |
| https://www.gurye.go.kr | 연결실패 | 3 |
| https://www.gurye.go.kr/tour | 연결실패 | 3 |
| https://www.k-pancreas.org | 연결실패 | 3 |
| http://www.kpan.or.kr/ | 연결실패 | 2 |
| https://gongsi.crefia.or.kr/portal/financialConInfo/cardPoint | timeout | 2 |
| https://health.mohw.go.kr | 연결실패 | 2 |
| https://koreanfood.rda.go.kr | 연결실패 | 2 |
| https://www.hadong.go.kr/tour.do | timeout | 2 |
| http://cancer.snuh.org/info/classification/list1.do?searchType=&tab=1&seq_no=2 | timeout | 1 |
| http://https://www.nfa.go.kr/nfa/news/pressrelease/press/?boardId=bbs_0000000000000010&mode=view&cntId=2079 | 연결실패 | 1 |
| http://lightcheongwadae.kr/ | 연결실패 | 1 |
| http://snuh.org/health/nMedInfo/nView.do?category=DIS&medid=AA000095 | timeout | 1 |
| http://www.accdesignhotel.com/ | 연결실패 | 1 |
| http://www.goldentulipincheon.com/ | 연결실패 | 1 |
| http://www.koreanair.com/ | timeout | 1 |
| http://www.kosleep.or.kr | 연결실패 | 1 |
| http://www.ksmngm.or.kr/ | 연결실패 | 1 |
| http://www.ourhotel-seoul.co.kr/ | 연결실패 | 1 |
| http://www.redbrickhoteljeju.com/ | 연결실패 | 1 |
| http://www.snuh.org | timeout | 1 |
| http://www.xn--220b95uoogw3d2yem4r.kr/ | 연결실패 | 1 |
| http://yugibang.co.kr | 연결실패 | 1 |
| https://alcard.kr/ | 연결실패 | 1 |
| https://culture.seoul.go.kr/culture/culture/cultureEvent/view.do?cultcode=154234&menuNo=200010 | timeout | 1 |
| https://edelweisspoolvilla.com/ | 연결실패 | 1 |
| https://event.lottecinema.co.kr/NLCHS/Events?eventId=101170014224006 | timeout | 1 |
| https://front.wemakeprice.com/main | 연결실패 | 1 |
| https://gurimh.or.kr/bbs/board.php?bo_table=special&wr_id=9 | 연결실패 | 1 |
| https://jgfestival.or.kr | 연결실패 | 1 |
| https://korea-pass.kr/ | 연결실패 | 1 |
| https://kpub.klia.or.kr | 연결실패 | 1 |
| https://m.kiwimbank.com/mobweb/kiwiCuEvtBridge.do | 연결실패 | 1 |
| https://m.kiwimbank.com/mobweb/kiwisavings/kiwiYouthSavingsProd.do | 연결실패 | 1 |
| https://online.kepco.co.kr/ | timeout | 1 |
| https://online.kepco.co.kr/PRM033D00 | timeout | 1 |
| https://online.kepco.co.kr/QRL001D00 | timeout | 1 |
| https://thefirstpoolvilla.co.kr/ | 연결실패 | 1 |
| https://thestay-healingpoolvilla.co.kr/ | 연결실패 | 1 |
| https://valet.hiparking.co.kr/main | 연결실패 | 1 |
| https://valet.hiparking.co.kr/reservation | 연결실패 | 1 |
| https://valet.hiparking.co.kr/reservationCheck | 연결실패 | 1 |
| https://www.bmw.co.kr/ko/bmw-korea/privacy-policy/notice-new.html | timeout | 1 |
| https://www.citadinesgw.com | 연결실패 | 1 |
| https://www.e-gen.or.kr/egen/holiday_medical.do?emergencyViewYn=Y | 연결실패 | 1 |
| https://www.ex.co.kr/site/com/pageProcess.do | timeout | 1 |
| https://www.g-health.kr | 연결실패 | 1 |
| https://www.hadong.go.kr | timeout | 1 |
| https://www.hyattgrandjeju.com | 연결실패 | 1 |
| https://www.igastrology.org | 연결실패 | 1 |
| https://www.knia.or.kr | timeout | 1 |
| https://www.kobus.co.kr/main.do | timeout | 1 |
| https://www.kobus.co.kr/mrs/mrscfmlgnchec.do | timeout | 1 |
| https://www.kobus.co.kr/mrs/rotinf.do | timeout | 1 |
| https://www.kobus.co.kr/oprninf/alcninqr/oprnAlcnPage.do | timeout | 1 |
| https://www.kobus.co.kr/ugd/trmlgd/Trmlgd.do | timeout | 1 |
| https://www.kobus.co.kr/ugd/trtrgd/Trtrgd.do | timeout | 1 |
| https://www.lavidol.co.kr/ | 연결실패 | 1 |
| https://www.megabox.co.kr | timeout | 1 |
| https://www.mydatacenter.or.kr:3441/myd/index/index.do | 연결실패 | 1 |
| https://www.myhome.go.kr/hws/portal/main/getMgtMainHubPage.do | timeout | 1 |
| https://www.opencheongwadae.kr/board?menuId=MENU002070100000000 | timeout | 1 |
| https://www.opencheongwadae.kr/board?menuId=MENU002070300000000 | timeout | 1 |
| https://www.opencheongwadae.kr/board?menuId=MENU002070400000000 | timeout | 1 |
| https://www.petbridgehotel.com/ | 연결실패 | 1 |
| https://www.shineville.com/ | 연결실패 | 1 |
| https://www.signielbusan.com | 연결실패 | 1 |
| https://www.snuh.org | timeout | 1 |
| https://xn--ob0bkuxdz53d0ve18ay3t1nat2c90bx9irt6a.kr/eng/apc/SAPC012M/page.do | 연결실패 | 1 |
| https://xn--ob0bkuxdz53d0ve18ay3t1nat2c90bx9irt6a.kr/eng/apc/SAPC014M/page.do | 연결실패 | 1 |
| https://xn--ob0bkuxdz53d0ve18ay3t1nat2c90bx9irt6a.kr/eng/apc/SAPC080M/page.do | 연결실패 | 1 |
| https://ylaccount.kinfa.or.kr/main | timeout | 1 |
| https://youth.jobaba.net/simulatedMeister | 연결실패 | 1 |

#### (blog-7) 확인 보류(403/429 봇 차단) — 121건 · 고유 URL 64개

| URL | 상태 | 등장 글 수 |
|---|---:|---:|
| https://www.mayoclinic.org | 403 | 22 |
| https://in-gold-queen.tistory.com/entry/%EC%83%88%EB%8A%94%EB%8F%88%EC%9D%80-%EC%97%86%EA%B2%8C | 403 | 11 |
| https://www.mayoclinic.org/ | 403 | 10 |
| https://in-gold-queen.tistory.com/entry/KB%EC%86%90%ED%95%B4%EB%B3%B4%ED%97%98-%EC%9C%A0%EB%B3%91%EC%9E%90-%EA%B0%84%ED%8E%B8%EB%B3%B4%ED%97%98-%EB%9D%BC%EC%9D%B8UP-%EC%95%8C%EC%95%84%EB%B3%B4%EC%9E%90 | 403 | 6 |
| https://in-gold-queen.tistory.com/entry/%EC%83%88%EB%8A%94%EB%8F%88%EC%9D%80-%EC%97%86%EA%B2%8C#%EC%A2%85%ED%95%A9%EB%B3%91%EC%9B%90_%EC%95%94_%EC%B9%98%EB%A3%8C_%EC%A7%80%EC%9B%90%EA%B8%88_1,000%EB%A7%8C%EC%9B%90_%EA%B0%80%EC%9E%85_%EC%8B%9C[%EC%97%B0%EA%B0%84_1%ED%9A%8C%ED%95%9C]_%EC%98%88%EC%8B%9C_%EC%9E%85%EB%8B%88%EB%8B%A4. | 403 | 4 |
| https://liverfoundation.org/ | 403 | 3 |
| https://www.mayoclinic.org/diseases-conditions/liver-problems/symptoms-causes/syc-20374502 | 403 | 3 |
| https://www.mayoclinic.org/tests-procedures/liver-function-tests/about/pac-20394595 | 403 | 3 |
| https://my-doctor.io/healthLab/info/2478/%EC%95%84%EA%B8%B0-%EC%9E%A5%EC%97%BC-%EA%B3%A0%EC%97%B4-%EB%8C%80%EC%B2%98 | 429 | 2 |
| https://www.mayoclinic.org/diseases-conditions/nonalcoholic-fatty-liver-disease/symptoms-causes/syc-20354567 | 403 | 2 |
| https://www.mayoclinic.org/tests-procedures/ultrasound/about/pac-20395177 | 403 | 2 |
| http://www.cgv.co.kr/ticket/ | 403 | 1 |
| http://www.hotelfore.com/premier-nampo | 403 | 1 |
| http://www.timeticket.co.kr/ | 403 | 1 |
| https://claude.ai/chat/3ce0c722-045f-41e3-8164-57004dab221b#%EB%A7%88%EB%AC%B4%EB%A6%AC | 403 | 1 |
| https://claude.ai/chat/3ce0c722-045f-41e3-8164-57004dab221b#%EC%9A%94%EC%95%BD%ED%91%9C-%ED%95%9C%EB%88%88%EC%97%90-%EB%B3%B4%EA%B8%B0 | 403 | 1 |
| https://claude.ai/chat/3ce0c722-045f-41e3-8164-57004dab221b#1-%EC%88%98%EB%A9%B4-%EB%A3%A8%ED%8B%B4%EB%B6%80%ED%84%B0-%EB%90%98%EB%8F%8C%EB%A0%A4%EB%9D%BC | 403 | 1 |
| https://claude.ai/chat/3ce0c722-045f-41e3-8164-57004dab221b#2-%ED%95%99%EA%B5%90-%ED%99%88%ED%8E%98%EC%9D%B4%EC%A7%80%EB%A5%BC-%EB%B0%98%EB%93%9C%EC%8B%9C-%ED%99%95%EC%9D%B8%ED%95%98%EB%9D%BC | 403 | 1 |
| https://claude.ai/chat/3ce0c722-045f-41e3-8164-57004dab221b#3-2026-%EC%8B%A0%EA%B7%9C-%EA%B5%90%EC%9C%A1-%EC%A0%95%EC%B1%85-%ED%95%99%EB%B6%80%EB%AA%A8%EA%B0%80-%EB%A8%BC%EC%A0%80-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%9C%EB%8B%A4 | 403 | 1 |
| https://claude.ai/chat/3ce0c722-045f-41e3-8164-57004dab221b#4-%EB%8B%B4%EC%9E%84-%EC%84%A0%EC%83%9D%EB%8B%98%EA%B3%BC-%EC%B2%AB-%EC%86%8C%ED%86%B5-%EB%B0%A9%EB%B2%95 | 403 | 1 |
| https://claude.ai/chat/3ce0c722-045f-41e3-8164-57004dab221b#5-%EC%95%84%EC%9D%B4%EC%9D%98-%EA%B0%90%EC%A0%95-%EC%83%81%ED%83%9C%EB%A5%BC-%EB%A7%A4%EC%9D%BC-%EC%B2%B4%ED%81%AC%ED%95%98%EB%9D%BC | 403 | 1 |
| https://claude.ai/chat/3ce0c722-045f-41e3-8164-57004dab221b#6-%ED%95%99%EC%8A%B5-%EA%B3%B5%EA%B0%84%EA%B3%BC-%EB%A3%A8%ED%8B%B4%EC%9D%84-%ED%95%A8%EA%BB%98-%EC%84%A4%EA%B3%84%ED%95%98%EB%9D%BC | 403 | 1 |
| https://claude.ai/chat/3ce0c722-045f-41e3-8164-57004dab221b#7-%EC%95%88%EC%A0%84%ED%95%9C-%EB%93%B1%ED%95%98%EA%B5%A3%EA%B8%B8-%EC%A0%90%EA%B2%80 | 403 | 1 |
| https://claude.ai/chat/3ce0c722-045f-41e3-8164-57004dab221b#qa-%EC%9E%90%EC%A3%BC-%EB%AC%BB%EB%8A%94-%EC%A7%88%EB%AC%B8 | 403 | 1 |
| https://diabetesjournals.org/care | 403 | 1 |
| https://emart.ssg.com/search.ssg?target=all&query=%ED%8E%98%EB%8B%AC%EB%B8%94%EB%9E%99%EB%B0%95%EC%8A%A4 | 403 | 1 |
| https://in-gold-queen.tistory.com/entry/%EC%9E%90%EB%8F%99%EC%B0%A8%EB%B3%B4%ED%97%98-%EB%8C%80%EC%A4%91%EA%B5%90%ED%86%B5%ED%95%A0%EC%9D%B8%ED%8A%B9%EC%95%BD-KB%EC%86%90%ED%95%B4%EB%B3%B4%ED%97%98-%EB%8B%A8%EB%8F%85%ED%8C%90%EB%A7%A4 | 403 | 1 |
| https://link.coupang.com/a/iDtWNrR6Oq | 403 | 1 |
| https://liverfoundation.org | 403 | 1 |
| https://m.lotteshopping.com/shpgnews/gate/SNM00000000000376988/C10906?utm_source=owned&utm_medium=link5 | 403 | 1 |
| https://namu.wiki/w/%E5%B0%84 | 403 | 1 |
| https://namu.wiki/w/%E7%85%A7 | 403 | 1 |
| https://smartstore.naver.com/onthebeach_glamping | 429 | 1 |
| https://terms.naver.com/entry.naver?docId=5646482&cid=60406&categoryId=60406 | 403 | 1 |
| https://terms.naver.com/entry.naver?docId=5733106&cid=59913&categoryId=59913%20 | 403 | 1 |
| https://terms.naver.com/entry.naver?docId=5733108&cid=59913&categoryId=59913 | 403 | 1 |
| https://terms.naver.com/entry.naver?docId=5751815&cid=59913&categoryId=59913 | 403 | 1 |
| https://valet.amanopark.co.kr/ | 403 | 1 |
| https://valet.amanopark.co.kr/booking | 403 | 1 |
| https://valet.amanopark.co.kr/booking-list | 403 | 1 |
| https://www.audi.co.kr/kr/web/ko/aboutaudi/customerinfo/evbattery.html | 403 | 1 |
| https://www.cgv.co.kr | 403 | 1 |
| https://www.heart.org | 403 | 1 |
| https://www.heart.org/ | 403 | 1 |
| https://www.journal-of-hepatology.eu/ | 403 | 1 |
| https://www.lottecinema.co.kr | 403 | 1 |
| https://www.lotteon.com/display/planV2/planDetail/101679 | 403 | 1 |
| https://www.lotteon.com/display/shop/seltDpShop/54025?mall_no=2&ch_no=101237&ch_dtl_no=1038135 | 403 | 1 |
| https://www.lotteon.com/display/shop/seltDpShop/56137 | 403 | 1 |
| https://www.lotteon.com/p/event/eventzonewinner/eventWinner?evNo=E20240503016729 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/chronic-fatigue-syndrome/symptoms-causes/syc-20360490 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/cirrhosis/symptoms-causes/syc-20351487 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/gastritis/symptoms-causes/syc-20355807 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/gerd/symptoms-causes/syc-20361940 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/liver-cancer/symptoms-causes/syc-20353659 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/migraine-symptoms-causes/syc-20360201 | 403 | 1 |
| https://www.mayoclinic.org/drugs-supplements-milk-thistle/art-20362885 | 403 | 1 |
| https://www.mayoclinic.org/healthy-lifestyle/nutrition-and-healthy-eating/expert-answers/detox-diets/faq-20058040 | 403 | 1 |
| https://www.mayoclinic.org/tests-procedures/ct-scan/about/pac-20393675 | 403 | 1 |
| https://www.mayoclinic.org/tests-procedures/mri/about/pac-20384768 | 403 | 1 |
| https://www.mercedes-benz.co.kr/passengercars/electric-battery.html | 403 | 1 |
| https://www.oliveyoung.co.kr/store/main/main.do?oy=0&t_page=%EA%B8%B0%ED%9A%8D%EC%A0%84&t_click=%ED%97%A4%EB%8D%94&t_header_type=%EB%A1%9C%EA%B3%A0 | 403 | 1 |
| https://www.ssg.com/search.ssg?target=all&query=%ED%8E%98%EB%8B%AC%EB%B8%94%EB%9E%99%EB%B0%95%EC%8A%A4 | 403 | 1 |
| https://www.volvocars.com/kr/ | 403 | 1 |

#### (blog-8) 리다이렉트(정상 도착) — 149참조 · 94쌍 (참고)

| 원래 URL | 최종 도착 URL | 상태 |
|---|---|---:|
| http://www.bokjiro.go.kr/ | https://www.bokjiro.go.kr/ssis-tbu/ | 200 |
| http://www.interpark.com/ | https://nol.yanolja.com:443/ | 200 |
| http://www.kpba.kr | https://www.kpba.kr/html/ | 200 |
| http://www.kpba.kr/ | https://www.kpba.kr/html/ | 200 |
| http://www.mohw.go.kr | https://www.mohw.go.kr:443/ | 200 |
| https://apps.apple.com/kr/app/%EA%B5%AD%EC%84%B8%EC%B2%AD-%ED%99%88%ED%83%9D%EC%8A%A4-%EC%86%90%ED%83%9D%EC%8A%A4/id495157796 | https://apps.apple.com/kr/app/%EA%B5%AD%EC%84%B8%EC%B2%AD-%ED%99%88%ED%83%9D%EC%8A%A4/id495157796 | 200 |
| https://apps.apple.com/kr/app/%EC%BD%94%EB%A0%88%EC%9D%BC%ED%86%A1/id1000558562 | https://apps.apple.com/kr/app/%EC%BD%94%EB%A0%88%EC%9D%BC/id1000558562 | 200 |
| https://apps.apple.com/kr/app/%ED%82%A4%EC%9C%84%EB%B1%85%ED%81%AC-kb%EC%A0%80%EC%B6%95%EC%9D%80%ED%96%89/id1006543056 | https://apps.apple.com/kr/app/kb%EC%A0%80%EC%B6%95%EC%9D%80%ED%96%89-%ED%82%A4%EC%9C%84%EB%B1%85%ED%81%AC/id1006543056 | 200 |
| https://apps.apple.com/kr/app/lifeplus-tribes/id1631958069 | https://apps.apple.com/kr/app/plus-%ED%8A%B8%EB%9D%BC%EC%9D%B4%EB%B8%8C/id1631958069 | 200 |
| https://blog.naver.com/jiyn74?Redirect=Write&categoryNo=9 | https://blog.naver.com/PostWriteForm.naver?blogId=jiyn74&Redirect=Write&categoryNo=9&redirect=Write&widgetTypeCall=true&noTrackingCode=true | 200 |
| https://britishlivertrust.org.uk/ | https://liveruk.org/ | 200 |
| https://cont.insure.or.kr/cont_web/insurance/insuranceStep01.do | https://cont.insure.or.kr/cont_web/ | 200 |
| https://fine.fss.or.kr | https://fine.fss.or.kr/fine/main/main.do?menuNo=900000 | 200 |
| https://health.harvard.edu/ | https://www.harvardhealth.org/ | 200 |
| https://instagram.com/4season.pettel | https://www.instagram.com/accounts/login/?next=https%3A%2F%2Fwww.instagram.com%2F4season.pettel&is_from_rle | 200 |
| https://kauth.kakao.com/oauth/authorize?response_type=code&client_id=6a3a3c23963abaee8969f03a8ec76b73&scope=profile%20account_email%20age_range%20phone_number%20birthyear%20birthday%20gender%20name&state=FEzP1LO9NbtVIFQA_BNRqNRqPMAW-V9rY-e78_9Z1co%3D&redirect_uri=http://api.lifecatch.co.kr/oauth2/callback/kakao | https://accounts.kakao.com/login?continue=https%3A%2F%2Fkauth.kakao.com%2Foauth%2Fauthorize%3Fresponse_type%3Dcode%26client_id%3D6a3a3c23963abaee8969f03a8ec76b73%26scope%3Dprofile%2520account_email%2520age_range%2520phone_number%2520birthyear%2520birthday%2520gender%2520name%26state%3DFEzP1LO9NbtVIFQA_BNRqNRqPMAW-V9rY-e78_9Z1co%253D%26redirect_uri%3Dhttp%253A%252F%252Fapi.lifecatch.co.kr%252Foauth2%252Fcallback%252Fkakao%26through_account%3Dtrue%26auth_tran_id%3DpC_4gBwsML3Oz2ozLk0BszN2Dxp3lHuPyMS3-nrTChcU7gAAAaKOyps4%26ka%3Dnull%2520ip%252F44.249.234.202 | 200 |
| https://korean.visitkorea.or.kr/list/travelinfo.do?service=digt | https://korean.visitkorea.or.kr/dgtourcard/ | 200 |
| https://korean.visitkorea.or.kr/travelmonth/benefits/local/seoul-incheon-gyeonggi.do | https://korean.visitkorea.or.kr/main/main.do | 200 |
| https://korean.visitkorea.or.kr/travelmonth/benefits/play.do | https://korean.visitkorea.or.kr/main/main.do | 200 |
| https://korean.visitkorea.or.kr/travelmonth/benefits/traffic.do | https://korean.visitkorea.or.kr/main/main.do | 200 |
| https://korean.visitkorea.or.kr/travelmonth/event/list.do | https://korean.visitkorea.or.kr/main/main.do | 200 |
| https://korean.visitkorea.or.kr/travelmonth/index.do | https://korean.visitkorea.or.kr/main/main.do | 200 |
| https://korean.visitkorea.or.kr/travelmonth/intro.do | https://korean.visitkorea.or.kr/main/main.do | 200 |
| https://korean.visitkorea.or.kr/travelmonth/special/list.do | https://korean.visitkorea.or.kr/main/main.do | 200 |
| https://korean.visitkorea.or.kr/travelmonth/spot/hidden.do | https://korean.visitkorea.or.kr/main/main.do | 200 |
| https://korean.visitkorea.or.kr/travelmonth/trend/list.do | https://korean.visitkorea.or.kr/main/main.do | 200 |
| https://m.dailypharm.com/newsView.html?ID=318418&utm_source=chatgpt.com | https://m.dailypharm.com/user/news/10406 | 200 |
| https://m.health.chosun.com/svc/news_view.html?contid=2024022002324 | https://health.chosun.com/site/data/html_dir/2024/02/20/2024022002324.html | 200 |
| https://m.onestore.co.kr/mobilepoc/apps/appsDetail.omp?prodId=0000771385 | https://m.onestore.co.kr/v2/ko-kr/app/0000771385 | 200 |
| https://m.onestore.co.kr/mobilepoc/apps/appsDetail.omp?prodId=0000771386 | https://m.onestore.co.kr/v2/ko-kr/app/0000771386 | 200 |
| https://m.sedaily.com/NewsView/2DBV5R5PBW | https://m.sedaily.com/article/13925734 | 200 |
| https://openads.co.kr/content/contentDetail?contsId=17605 | https://www.openads.co.kr:443/content/contentDetail?contsId=17605 | 200 |
| https://search.danawa.com/dsearch.php?k1=%ED%8E%98%EB%8B%AC+%EB%B8%94%EB%9E%99%EB%B0%95%EC%8A%A4&module=goods&act=dispMain | https://search.danawa.com/?k1=%ED%8E%98%EB%8B%AC+%EB%B8%94%EB%9E%99%EB%B0%95%EC%8A%A4&module=goods&act=dispMain | 200 |
| https://terms.naver.com/entry.naver?docId=5646482&cid=60406&categoryId=60406 | https://terms.naver.com/%EC%A7%88%EB%B3%91-%EC%9D%98%ED%95%99/%EA%B0%91%EC%83%81%EC%84%A0%EC%95%94-0l6Rd15KXikxCMVfYGNfGT | 403 |
| https://terms.naver.com/entry.naver?docId=5733106&cid=59913&categoryId=59913%20 | https://terms.naver.com/%EC%95%BD%ED%95%99/%EC%84%B8%ED%8F%AC%EB%8F%85%EC%84%B1-%ED%95%AD%EC%95%94%EC%A0%9C-5zopiMwtxykAtFHKtaHSt7 | 403 |
| https://terms.naver.com/entry.naver?docId=5733108&cid=59913&categoryId=59913 | https://terms.naver.com/%EC%95%BD%ED%95%99/%EB%A9%B4%EC%97%AD%ED%95%AD%EC%95%94%EC%A0%9C-2siAKxVBDAP84aAiJolPyM | 403 |
| https://terms.naver.com/entry.naver?docId=5751815&cid=59913&categoryId=59913 | https://terms.naver.com/%EC%95%BD%ED%95%99/%ED%91%9C%EC%A0%81%ED%95%AD%EC%95%94%EC%A0%9C-621YxLVUhzOZ4ZXdRtcLQA | 403 |
| https://tour.jeonju.go.kr | https://tour.jeonju.go.kr/index.jeonju#content | 200 |
| https://tv.naver.com/v/43845222 | https://m.naver.com/shorts/?seedMediaId=17E1099009143D5C2996B687DC9ED1097E6F&serviceType=NTV&recType=AIRS | 200 |
| https://tv.naver.com/v/8242315 | https://m.naver.com/shorts/?seedMediaId=86F83E574241AAE2150BC2262953FCCA04AD&serviceType=NTV&recType=AIRS | 200 |
| https://www.airport.kr/ap/ko/tpt/busRouteList.do | https://www.airport.kr/ap_ko/1037/subview.do | 200 |
| https://www.airport.kr/ap_lp/ko/tpt/parinf/parinft1/parinft1.do | https://www.airport.kr/ap_ko/957/subview.do | 200 |
| https://www.airport.kr/ap_lp/ko/tpt/parinf/parinft2/parinft2.do | https://www.airport.kr/ap_ko/1037/subview.do | 200 |
| https://www.airport.kr/ap_lp/ko/tpt/parinf/valserguit1/valserguit1.do | https://www.airport.kr/ap_ko/1037/subview.do | 200 |
| https://www.airport.kr/ap_lp/ko/tpt/pblctpt/busstoinft1/busstoinft1.do | https://www.airport.kr/ap_ko/1037/subview.do | 200 |
| https://www.airport.kr/ap_lp/ko/tpt/pblctpt/pblctpt1/ggnight/ggnight.do | https://www.airport.kr/ap_ko/1037/subview.do | 200 |
| https://www.angel-robotics.com/ko/introduce/overview.php | https://www.angel-robotics.com/ko | 200 |
| https://www.angel-robotics.com/ko/media/library/press-release.php | https://www.angel-robotics.com/ko | 200 |
| https://www.angel-robotics.com/ko/products/suit/walkon-suit.php | https://www.angel-robotics.com/ko | 200 |
| https://www.bokjiro.go.kr | https://www.bokjiro.go.kr/ssis-tbu/ | 200 |
| https://www.cancer.go.kr/lay1/program/S1T307C851/contents.do | http://ncc.re.kr/common/error/ncc_re_kr.jsp | 200 |
| https://www.cdc.gov | https://www.cdc.gov/index.html | 200 |
| https://www.cdc.gov/ | https://www.cdc.gov/index.html | 200 |
| https://www.changwon.go.kr | https://www.changwon.go.kr/cwportal/main.web | 200 |
| https://www.changwon.go.kr/tour/ | https://www.changwon.go.kr/tour/index.do?siteCd=001 | 200 |
| https://www.dietitian.or.kr | https://www.dietitian.or.kr/index.do | 200 |
| https://www.easylaw.go.kr/CSP/Main.laf | https://www.easylaw.go.kr/CSP/Main.do | 200 |
| https://www.eisai.com | https://www.eisai.com/index.html | 200 |
| https://www.eisai.com/ | https://www.eisai.com/index.html | 200 |
| https://www.enuri.com/detail.jsp?modelno=103316875 | https://price.enuri.com/catalog/103316875 | 200 |
| … 외 34쌍 | 전체 목록은 `handoffs/2026-12-19-full-blog-audit-findings.json` | |

### 2-7. `gq.gold-queen.com` — 공개 343편

- 본문 이미지 2841참조 / 고유 2066 · 본문 링크 2981참조 / 고유 612 · 확정 오류 **192** · 접속 불가 65 · 확인 보류 35 · 리다이렉트 151

#### (gq-1) 잘못된 도메인 링크(`https://gold-queen.com/entry/…`, 서브도메인 누락) — 147건 · 고유 URL 72개 · 44편

→ 티스토리 글 안에서 `gq.gold-queen.com` 대신 `gold-queen.com` 으로 적혀 모두 404. 치환안(60 fixable / 12 no_target)은 토리 보고 `handoffs/2026-12-19-tistory-3-audit-tori.md` 참고.

| 글 제목 | 글 URL | 깨진 링크 수 |
|---|---|---:|
| 면역항암치료란 무엇이고 표적항암치료와 어떤 차이가 있을까? | https://gq.gold-queen.com/entry/%EB%A9%B4%EC%97%AD%ED%95%AD%EC%95%94%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%ED%91%9C%EC%A0%81%ED%95%AD%EC%95%94%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%A4-%EC%B0%A8%EC%9D%B4%EA%B0%80-%EC%9E%88%EC%9D%84%EA%B9%8C | 6 |
| 간암 간이식 시기와 생체 및 뇌사자 이식 차이, 비용 총정리 | https://gq.gold-queen.com/entry/%EA%B0%84%EC%95%94-%EA%B0%84%EC%9D%B4%EC%8B%9D-%EC%8B%9C%EA%B8%B0%EC%99%80-%EC%83%9D%EC%B2%B4-%EB%B0%8F-%EB%87%8C%EC%82%AC%EC%9E%90-%EC%9D%B4%EC%8B%9D-%EC%B0%A8%EC%9D%B4-%EB%B9%84%EC%9A%A9-%EC%B4%9D%EC%A0%95%EB%A6%AC | 4 |
| 혈전제거술이란? 뇌경색 골든타임 사수하는 막힌 혈관 치료 과정 총정리 | https://gq.gold-queen.com/entry/%ED%98%88%EC%A0%84%EC%A0%9C%EA%B1%B0%EC%88%A0%EC%9D%B4%EB%9E%80-%EB%87%8C%EA%B2%BD%EC%83%89-%EA%B3%A8%EB%93%A0%ED%83%80%EC%9E%84-%EC%82%AC%EC%88%98%ED%95%98%EB%8A%94-%EB%A7%89%ED%9E%8C-%ED%98%88%EA%B4%80-%EC%B9%98%EB%A3%8C-%EA%B3%BC%EC%A0%95-%EC%B4%9D%EC%A0%95%EB%A6%AC | 4 |
| 심장판막 수술은 꼭 해야 할까? TAVI와 개흉수술 차이 쉽게 정리 | https://gq.gold-queen.com/entry/%EC%8B%AC%EC%9E%A5%ED%8C%90%EB%A7%89-%EC%88%98%EC%88%A0%EC%9D%80-%EA%BC%AD-%ED%95%B4%EC%95%BC-%ED%95%A0%EA%B9%8C-TAVI%EC%99%80-%EA%B0%9C%ED%9D%89%EC%88%98%EC%88%A0-%EC%B0%A8%EC%9D%B4-%EC%89%BD%EA%B2%8C-%EC%A0%95%EB%A6%AC | 4 |
| TAVI 시술 비용 대상 보험 적용 가슴 안 열고 심장판막 교체하는 방법 | https://gq.gold-queen.com/entry/TAVI-%EC%8B%9C%EC%88%A0-%EB%B9%84%EC%9A%A9-%EB%8C%80%EC%83%81-%EB%B3%B4%ED%97%98-%EC%A0%81%EC%9A%A9-%EA%B0%80%EC%8A%B4-%EC%95%88-%EC%97%B4%EA%B3%A0-%EC%8B%AC%EC%9E%A5%ED%8C%90%EB%A7%89-%EA%B5%90%EC%B2%B4%ED%95%98%EB%8A%94-%EB%B0%A9%EB%B2%95 | 4 |
| 뇌출혈 수술 후 조심해야 할 것들과 올바른 재활 및 재발 방지 가이드 | https://gq.gold-queen.com/entry/%EB%87%8C%EC%B6%9C%ED%98%88-%EC%88%98%EC%88%A0-%ED%9B%84-%EC%A1%B0%EC%8B%AC%ED%95%B4%EC%95%BC-%ED%95%A0-%EA%B2%83%EB%93%A4%EA%B3%BC-%EC%98%AC%EB%B0%94%EB%A5%B8-%EC%9E%AC%ED%99%9C-%EB%B0%8F-%EC%9E%AC%EB%B0%9C-%EB%B0%A9%EC%A7%80-%EA%B0%80%EC%9D%B4%EB%93%9C | 4 |
| "암보험 해지하고 새로 가입하면 더 좋을까? 많은 사람들이 착각하는 이유 (실전 점검 가이드)" | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%ED%95%B4%EC%A7%80%ED%95%98%EA%B3%A0-%EC%83%88%EB%A1%9C-%EA%B0%80%EC%9E%85%ED%95%98%EB%A9%B4-%EB%8D%94-%EC%A2%8B%EC%9D%84%EA%B9%8C-%EB%A7%8E%EC%9D%80-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%B4-%EC%B0%A9%EA%B0%81%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0-%EC%8B%A4%EC%A0%84-%EC%A0%90%EA%B2%80-%EA%B0%80%EC%9D%B4%EB%93%9C | 4 |
| 암보험 가입 시 직업이 중요한 이유, 직장인·자영업자·프리랜서가 꼭 알아야 할 점 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%EC%8B%9C-%EC%A7%81%EC%97%85%EC%9D%B4-%EC%A4%91%EC%9A%94%ED%95%9C-%EC%9D%B4%EC%9C%A0-%EC%A7%81%EC%9E%A5%EC%9D%B8%C2%B7%EC%9E%90%EC%98%81%EC%97%85%EC%9E%90%C2%B7%ED%94%84%EB%A6%AC%EB%9E%9C%EC%84%9C%EA%B0%80-%EA%BC%AD-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-%EC%A0%90 | 4 |
| 고주파열치료란 무엇이고 간암 치료에서 수술 대신 많이 사용하는 이유는? | https://gq.gold-queen.com/entry/%EA%B3%A0%EC%A3%BC%ED%8C%8C%EC%97%B4%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EA%B0%84%EC%95%94-%EC%B9%98%EB%A3%8C%EC%97%90%EC%84%9C-%EC%88%98%EC%88%A0-%EB%8C%80%EC%8B%A0-%EB%A7%8E%EC%9D%B4-%EC%82%AC%EC%9A%A9%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0%EB%8A%94 | 4 |
| 관상동맥우회술 스텐트 차이부터 대상 회복 보험까지 총정리 | https://gq.gold-queen.com/entry/%EA%B4%80%EC%83%81%EB%8F%99%EB%A7%A5%EC%9A%B0%ED%9A%8C%EC%88%A0-%EC%8A%A4%ED%85%90%ED%8A%B8-%EC%B0%A8%EC%9D%B4%EB%B6%80%ED%84%B0-%EB%8C%80%EC%83%81-%ED%9A%8C%EB%B3%B5-%EB%B3%B4%ED%97%98%EA%B9%8C%EC%A7%80-%EC%B4%9D%EC%A0%95%EB%A6%AC | 4 |
| 건강검진 후 암보험 가입, 무엇을 준비해야 할까? 가입 전 필수 확인 사항 | https://gq.gold-queen.com/entry/%EA%B1%B4%EA%B0%95%EA%B2%80%EC%A7%84-%ED%9B%84-%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%EB%AC%B4%EC%97%87%EC%9D%84-%EC%A4%80%EB%B9%84%ED%95%B4%EC%95%BC-%ED%95%A0%EA%B9%8C-%EA%B0%80%EC%9E%85-%EC%A0%84-%ED%95%84%EC%88%98-%ED%99%95%EC%9D%B8-%EC%82%AC%ED%95%AD | 4 |
| 다빈치 로봇수술 비용부터 건강보험과 실손보험 적용까지 한눈에 비교하기 | https://gq.gold-queen.com/entry/%EB%8B%A4%EB%B9%88%EC%B9%98-%EB%A1%9C%EB%B4%87%EC%88%98%EC%88%A0-%EB%B9%84%EC%9A%A9%EB%B6%80%ED%84%B0-%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%EA%B3%BC-%EC%8B%A4%EC%86%90%EB%B3%B4%ED%97%98-%EC%A0%81%EC%9A%A9%EA%B9%8C%EC%A7%80-%ED%95%9C%EB%88%88%EC%97%90-%EB%B9%84%EA%B5%90%ED%95%98%EA%B8%B0 | 4 |
| ADC 항암제란 무엇이며 기존 치료와 어떻게 다를까요? | https://gq.gold-queen.com/entry/ADC-%ED%95%AD%EC%95%94%EC%A0%9C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EB%A9%B0-%EA%B8%B0%EC%A1%B4-%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%BB%EA%B2%8C-%EB%8B%A4%EB%A5%BC%EA%B9%8C%EC%9A%94 | 4 |
| 간암 색전술(TACE)이란 무엇이고 시술 과정부터 비용까지 총정리 | https://gq.gold-queen.com/entry/%EA%B0%84%EC%95%94-%EC%83%89%EC%A0%84%EC%88%A0TACE%EC%9D%B4%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%8B%9C%EC%88%A0-%EA%B3%BC%EC%A0%95%EB%B6%80%ED%84%B0-%EB%B9%84%EC%9A%A9%EA%B9%8C%EC%A7%80-%EC%B4%9D%EC%A0%95%EB%A6%AC | 4 |
| 양성자치료란 무엇이고 중입자치료와 어떤 차이가 있을까? | https://gq.gold-queen.com/entry/%EC%96%91%EC%84%B1%EC%9E%90%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%A4%91%EC%9E%85%EC%9E%90%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%A4-%EC%B0%A8%EC%9D%B4%EA%B0%80-%EC%9E%88%EC%9D%84%EA%B9%8C | 4 |
| 암보험 진단금은 언제 지급될까? 보험금 지급 심사 절차 쉽게 이해하기 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%A7%84%EB%8B%A8%EA%B8%88%EC%9D%80-%EC%96%B8%EC%A0%9C-%EC%A7%80%EA%B8%89%EB%90%A0%EA%B9%8C-%EB%B3%B4%ED%97%98%EA%B8%88-%EC%A7%80%EA%B8%89-%EC%8B%AC%EC%82%AC-%EC%A0%88%EC%B0%A8-%EC%89%BD%EA%B2%8C-%EC%9D%B4%ED%95%B4%ED%95%98%EA%B8%B0 | 4 |
| CAR-T 치료란 무엇이고 혈액암 치료 과정과 비용을 줄이는 방법은? | https://gq.gold-queen.com/entry/CAR-T-%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%ED%98%88%EC%95%A1%EC%95%94-%EC%B9%98%EB%A3%8C-%EA%B3%BC%EC%A0%95%EA%B3%BC-%EB%B9%84%EC%9A%A9%EC%9D%84-%EC%A4%84%EC%9D%B4%EB%8A%94-%EB%B0%A9%EB%B2%95%EC%9D%80 | 4 |
| 뇌동맥류 진단 후 선택하는 코일색전술과 클립결찰술의 모든 것 | https://gq.gold-queen.com/entry/%EB%87%8C%EB%8F%99%EB%A7%A5%EB%A5%98-%EC%A7%84%EB%8B%A8-%ED%9B%84-%EC%84%A0%ED%83%9D%ED%95%98%EB%8A%94-%EC%BD%94%EC%9D%BC%EC%83%89%EC%A0%84%EC%88%A0%EA%B3%BC-%ED%81%B4%EB%A6%BD%EA%B2%B0%EC%B0%B0%EC%88%A0%EC%9D%98-%EB%AA%A8%EB%93%A0-%EA%B2%83 | 3 |
| 뇌종양 수술 방법의 모든 것: 개두술부터 감마나이프까지 비교 | https://gq.gold-queen.com/entry/%EB%87%8C%EC%A2%85%EC%96%91-%EC%88%98%EC%88%A0-%EB%B0%A9%EB%B2%95%EC%9D%98-%EB%AA%A8%EB%93%A0-%EA%B2%83-%EA%B0%9C%EB%91%90%EC%88%A0%EB%B6%80%ED%84%B0-%EA%B0%90%EB%A7%88%EB%82%98%EC%9D%B4%ED%94%84%EA%B9%8C%EC%A7%80-%EB%B9%84%EA%B5%90 | 3 |
| 말초동맥질환 초기증상과 걸을 때 종아리 통증의 이유 | https://gq.gold-queen.com/entry/%EB%A7%90%EC%B4%88%EB%8F%99%EB%A7%A5%EC%A7%88%ED%99%98-%EC%B4%88%EA%B8%B0%EC%A6%9D%EC%83%81%EA%B3%BC-%EA%B1%B8%EC%9D%84-%EB%95%8C-%EC%A2%85%EC%95%84%EB%A6%AC-%ED%86%B5%EC%A6%9D%EC%9D%98-%EC%9D%B4%EC%9C%A0 | 3 |
| 간암 보험금 청구 서류 진단비·수술비·실손보험 완벽 정리 | https://gq.gold-queen.com/entry/%EA%B0%84%EC%95%94-%EB%B3%B4%ED%97%98%EA%B8%88-%EC%B2%AD%EA%B5%AC-%EC%84%9C%EB%A5%98-%EC%A7%84%EB%8B%A8%EB%B9%84%C2%B7%EC%88%98%EC%88%A0%EB%B9%84%C2%B7%EC%8B%A4%EC%86%90%EB%B3%B4%ED%97%98-%EC%99%84%EB%B2%BD-%EC%A0%95%EB%A6%AC | 3 |
| 심부전 환자가 매일 체중을 재야 하는 이유와 악화 징후 확인법 | https://gq.gold-queen.com/entry/%EC%8B%AC%EB%B6%80%EC%A0%84-%ED%99%98%EC%9E%90%EA%B0%80-%EB%A7%A4%EC%9D%BC-%EC%B2%B4%EC%A4%91%EC%9D%84-%EC%9E%AC%EC%95%BC-%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0%EC%99%80-%EC%95%85%ED%99%94-%EC%A7%95%ED%9B%84-%ED%99%95%EC%9D%B8%EB%B2%95 | 3 |
| 간암 재발 원인과 치료 후 필수 검사 및 추적관리 가이드 | https://gq.gold-queen.com/entry/%EA%B0%84%EC%95%94-%EC%9E%AC%EB%B0%9C-%EC%9B%90%EC%9D%B8%EA%B3%BC-%EC%B9%98%EB%A3%8C-%ED%9B%84-%ED%95%84%EC%88%98-%EA%B2%80%EC%82%AC-%EB%B0%8F-%EC%B6%94%EC%A0%81%EA%B4%80%EB%A6%AC-%EA%B0%80%EC%9D%B4%EB%93%9C | 3 |
| 뇌동맥류 수술비용과 건강보험·실손보험 적용 가이드 | https://gq.gold-queen.com/entry/%EB%87%8C%EB%8F%99%EB%A7%A5%EB%A5%98-%EC%88%98%EC%88%A0%EB%B9%84%EC%9A%A9%EA%B3%BC-%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%C2%B7%EC%8B%A4%EC%86%90%EB%B3%B4%ED%97%98-%EC%A0%81%EC%9A%A9-%EA%B0%80%EC%9D%B4%EB%93%9C | 3 |
| 심부전으로 다리가 붓는 이유와 심장이 보내는 경고 신호들 | https://gq.gold-queen.com/entry/%EC%8B%AC%EB%B6%80%EC%A0%84%EC%9C%BC%EB%A1%9C-%EB%8B%A4%EB%A6%AC%EA%B0%80-%EB%B6%93%EB%8A%94-%EC%9D%B4%EC%9C%A0%EC%99%80-%EC%8B%AC%EC%9E%A5%EC%9D%B4-%EB%B3%B4%EB%82%B4%EB%8A%94-%EA%B2%BD%EA%B3%A0-%EC%8B%A0%ED%98%B8%EB%93%A4 | 3 |
| "남편 보험만 있으면 될까? 부부가 암보험 가입할 때 가장 많이 하는 실수 (보장 균형 실전 가이… | https://gq.gold-queen.com/entry/%EB%82%A8%ED%8E%B8-%EB%B3%B4%ED%97%98%EB%A7%8C-%EC%9E%88%EC%9C%BC%EB%A9%B4-%EB%90%A0%EA%B9%8C-%EB%B6%80%EB%B6%80%EA%B0%80-%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85%ED%95%A0-%EB%95%8C-%EA%B0%80%EC%9E%A5-%EB%A7%8E%EC%9D%B4-%ED%95%98%EB%8A%94-%EC%8B%A4%EC%88%98-%EB%B3%B4%EC%9E%A5-%EA%B7%A0%ED%98%95-%EC%8B%A4%EC%A0%84-%EA%B0%80%EC%9D%B4%EB%93%9C | 3 |
| 간 절제술이란 무엇이고 간암 수술 가능 여부부터 비용까지 총정리 | https://gq.gold-queen.com/entry/%EA%B0%84-%EC%A0%88%EC%A0%9C%EC%88%A0%EC%9D%B4%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EA%B0%84%EC%95%94-%EC%88%98%EC%88%A0-%EA%B0%80%EB%8A%A5-%EC%97%AC%EB%B6%80%EB%B6%80%ED%84%B0-%EB%B9%84%EC%9A%A9%EA%B9%8C%EC%A7%80-%EC%B4%9D%EC%A0%95%EB%A6%AC | 3 |
| 자녀 암보험 고민 끝, 10년 차 부모가 알려주는 실패 없는 설계 가이드 | https://gq.gold-queen.com/entry/%EC%9E%90%EB%85%80-%EC%95%94%EB%B3%B4%ED%97%98-%EA%B3%A0%EB%AF%BC-%EB%81%9D-10%EB%85%84-%EC%B0%A8-%EB%B6%80%EB%AA%A8%EA%B0%80-%EC%95%8C%EB%A0%A4%EC%A3%BC%EB%8A%94-%EC%8B%A4%ED%8C%A8-%EC%97%86%EB%8A%94-%EC%84%A4%EA%B3%84-%EA%B0%80%EC%9D%B4%EB%93%9C | 3 |
| "암보험 보험료가 계속 오르는 이유, 가입자는 무엇을 확인해야 할까? (보험증권 분석 실전 가이드… | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%B3%B4%ED%97%98%EB%A3%8C%EA%B0%80-%EA%B3%84%EC%86%8D-%EC%98%A4%EB%A5%B4%EB%8A%94-%EC%9D%B4%EC%9C%A0-%EA%B0%80%EC%9E%85%EC%9E%90%EB%8A%94-%EB%AC%B4%EC%97%87%EC%9D%84-%ED%99%95%EC%9D%B8%ED%95%B4%EC%95%BC-%ED%95%A0%EA%B9%8C-%EB%B3%B4%ED%97%98%EC%A6%9D%EA%B6%8C-%EB%B6%84%EC%84%9D-%EC%8B%A4%EC%A0%84-%EA%B0%80%EC%9D%B4%EB%93%9C | 3 |
| 암보험 자동이체 계좌, | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%9E%90%EB%8F%99%EC%9D%B4%EC%B2%B4-%EA%B3%84%EC%A2%8C-%EA%B7%B8%EB%8C%80%EB%A1%9C-%EB%91%90%EB%A9%B4-%EB%90%98%EA%B2%A0%EC%A7%80%EA%B0%80-%EC%B4%88%EB%9E%98%ED%95%98%EB%8A%94-%EC%B9%98%EB%AA%85%EC%A0%81-%EA%B2%B0%EA%B3%BC | 3 |
| 심방세동 환자가 항응고제를 먹는 이유와 혈전 예방 총정리 | https://gq.gold-queen.com/entry/%EC%8B%AC%EB%B0%A9%EC%84%B8%EB%8F%99-%ED%99%98%EC%9E%90%EA%B0%80-%ED%95%AD%EC%9D%91%EA%B3%A0%EC%A0%9C%EB%A5%BC-%EB%A8%B9%EB%8A%94-%EC%9D%B4%EC%9C%A0%EC%99%80-%ED%98%88%EC%A0%84-%EC%98%88%EB%B0%A9-%EC%B4%9D%EC%A0%95%EB%A6%AC | 3 |
| 암보험 수익자 지정, 가족의 미래를 결정하는 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%88%98%EC%9D%B5%EC%9E%90-%EC%A7%80%EC%A0%95-%EA%B0%80%EC%A1%B1%EC%9D%98-%EB%AF%B8%EB%9E%98%EB%A5%BC-%EA%B2%B0%EC%A0%95%ED%95%98%EB%8A%94-%EB%A7%88%EC%A7%80%EB%A7%89-%ED%95%9C-%EC%A4%84%EC%9D%98-%EC%A4%91%EC%9A%94%EC%84%B1 | 3 |
| 뇌경색 치료 골든타임의 모든 것과 최신 시술 원리 | https://gq.gold-queen.com/entry/%EB%87%8C%EA%B2%BD%EC%83%89-%EC%B9%98%EB%A3%8C-%EA%B3%A8%EB%93%A0%ED%83%80%EC%9E%84%EC%9D%98-%EB%AA%A8%EB%93%A0-%EA%B2%83%EA%B3%BC-%EC%B5%9C%EC%8B%A0-%EC%8B%9C%EC%88%A0-%EC%9B%90%EB%A6%AC | 3 |
| 암보험 가입 후 주소 변경 안 했다면? 10년 차 부모가 알려주는 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%ED%9B%84-%EC%A3%BC%EC%86%8C-%EB%B3%80%EA%B2%BD-%EC%95%88-%ED%96%88%EB%8B%A4%EB%A9%B4-10%EB%85%84-%EC%B0%A8-%EB%B6%80%EB%AA%A8%EA%B0%80-%EC%95%8C%EB%A0%A4%EC%A3%BC%EB%8A%94-%EB%B3%B4%ED%97%98-%EA%B4%80%EB%A6%AC%EC%9D%98-%EA%B8%B0%EC%88%A0 | 3 |
| 암보험 보험증권 안 보는 사람들의 공통점, 나중에 후회하는 이유 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%B3%B4%ED%97%98%EC%A6%9D%EA%B6%8C-%EC%95%88-%EB%B3%B4%EB%8A%94-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%98-%EA%B3%B5%ED%86%B5%EC%A0%90-%EB%82%98%EC%A4%91%EC%97%90-%ED%9B%84%ED%9A%8C%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0 | 3 |
| 암보험 20년납 vs 30년납, 10년 차 재무 설계사가 전하는 결정의 기술 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-20%EB%85%84%EB%82%A9-vs-30%EB%85%84%EB%82%A9-10%EB%85%84-%EC%B0%A8-%EC%9E%AC%EB%AC%B4-%EC%84%A4%EA%B3%84%EC%82%AC%EA%B0%80-%EC%A0%84%ED%95%98%EB%8A%94-%EA%B2%B0%EC%A0%95%EC%9D%98-%EA%B8%B0%EC%88%A0 | 3 |
| 암보험 특약, | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%ED%8A%B9%EC%95%BD-%EB%8B%A4%EB%8B%A4%EC%9D%B5%EC%84%A0%EC%9D%BC%EA%B9%8C-10%EB%85%84-%EC%B0%A8-%EC%9E%AC%EB%AC%B4-%EC%84%A4%EA%B3%84%EC%82%AC%EA%B0%80-%EC%95%8C%EB%A0%A4%EC%A3%BC%EB%8A%94-%EC%84%A0%ED%83%9D%EA%B3%BC-%EC%A7%91%EC%A4%91-%EC%A0%84%EB%9E%B5 | 3 |
| "암보험이 있는 줄도 몰랐다? 생각보다 많은 사람들이 놓치는 숨은 보험 확인법 (증권 분석 실전 … | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98%EC%9D%B4-%EC%9E%88%EB%8A%94-%EC%A4%84%EB%8F%84-%EB%AA%B0%EB%9E%90%EB%8B%A4-%EC%83%9D%EA%B0%81%EB%B3%B4%EB%8B%A4-%EB%A7%8E%EC%9D%80-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%B4-%EB%86%93%EC%B9%98%EB%8A%94-%EC%88%A8%EC%9D%80-%EB%B3%B4%ED%97%98-%ED%99%95%EC%9D%B8%EB%B2%95-%EC%A6%9D%EA%B6%8C-%EB%B6%84%EC%84%9D-%EC%8B%A4%EC%A0%84-%EA%B0%80%EC%9D%B4%EB%93%9C | 3 |
| 암보험 보험료가 아깝게 느껴질 때, 해지 전 반드시 확인해야 할 7가지 기준 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%B3%B4%ED%97%98%EB%A3%8C%EA%B0%80-%EC%95%84%EA%B9%9D%EA%B2%8C-%EB%8A%90%EA%BB%B4%EC%A7%88-%EB%95%8C-%ED%95%B4%EC%A7%80-%EC%A0%84-%EB%B0%98%EB%93%9C%EC%8B%9C-%ED%99%95%EC%9D%B8%ED%95%B4%EC%95%BC-%ED%95%A0-7%EA%B0%80%EC%A7%80-%EA%B8%B0%EC%A4%80 | 3 |
| "30대 암보험 가입자, 가장 많이 후회하는 선택 5가지는?" 2026년판 보장 점검 가이드 | https://gq.gold-queen.com/entry/30%EB%8C%80-%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85%EC%9E%90-%EA%B0%80%EC%9E%A5-%EB%A7%8E%EC%9D%B4-%ED%9B%84%ED%9A%8C%ED%95%98%EB%8A%94-%EC%84%A0%ED%83%9D-5%EA%B0%80%EC%A7%80%EB%8A%94-2026%EB%85%84%ED%8C%90-%EB%B3%B4%EC%9E%A5-%EC%A0%90%EA%B2%80-%EA%B0%80%EC%9D%B4%EB%93%9C | 3 |
| 액체생검이란 무엇이고 조직검사와 어떻게 다를까? 최신 암 진단 기술 핵심 정리 | https://gq.gold-queen.com/entry/%EC%95%A1%EC%B2%B4%EC%83%9D%EA%B2%80%EC%9D%B4%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%A1%B0%EC%A7%81%EA%B2%80%EC%82%AC%EC%99%80-%EC%96%B4%EB%96%BB%EA%B2%8C-%EB%8B%A4%EB%A5%BC%EA%B9%8C-%EC%B5%9C%EC%8B%A0-%EC%95%94-%EC%A7%84%EB%8B%A8-%EA%B8%B0%EC%88%A0-%ED%95%B5%EC%8B%AC-%EC%A0%95%EB%A6%AC | 3 |
| 중입자치료란 무엇이고 일반 방사선치료와 어떤 차이가 있을까? | https://gq.gold-queen.com/entry/%EC%A4%91%EC%9E%85%EC%9E%90%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%9D%BC%EB%B0%98-%EB%B0%A9%EC%82%AC%EC%84%A0%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%A4-%EC%B0%A8%EC%9D%B4%EA%B0%80-%EC%9E%88%EC%9D%84%EA%B9%8C | 3 |
| 심근경색 전조증상 5가지: 체한 것 같다고요? 생사를 가르는 | https://gq.gold-queen.com/entry/%EC%8B%AC%EA%B7%BC%EA%B2%BD%EC%83%89-%EC%A0%84%EC%A1%B0%EC%A6%9D%EC%83%81-5%EA%B0%80%EC%A7%80-%EC%B2%B4%ED%95%9C-%EA%B2%83-%EA%B0%99%EB%8B%A4%EA%B3%A0%EC%9A%94-%EC%83%9D%EC%82%AC%EB%A5%BC-%EA%B0%80%EB%A5%B4%EB%8A%94-%EA%B3%A8%EB%93%A0%ED%83%80%EC%9E%84-%EC%8B%A0%ED%98%B8 | 1 |
| 뇌혈관 질환 예방 가이드: 뇌졸중 전조증상부터 혈관 나이 되돌리는 법까지 | https://gq.gold-queen.com/entry/%EB%87%8C%ED%98%88%EA%B4%80-%EC%A7%88%ED%99%98-%EC%98%88%EB%B0%A9-%EA%B0%80%EC%9D%B4%EB%93%9C-%EB%87%8C%EC%A1%B8%EC%A4%91-%EC%A0%84%EC%A1%B0%EC%A6%9D%EC%83%81%EB%B6%80%ED%84%B0-%ED%98%88%EA%B4%80-%EB%82%98%EC%9D%B4-%EB%90%98%EB%8F%8C%EB%A6%AC%EB%8A%94-%EB%B2%95%EA%B9%8C%EC%A7%80 | 1 |

<details><summary>고유 링크 72개 목록</summary>

- https://gold-queen.com/entry/%EA%B0%84%EC%95%94-%EC%83%89%EC%A0%84%EC%88%A0TACE%EC%9D%B4%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%8B%9C%EC%88%A0-%EA%B3%BC%EC%A0%95%EB%B6%80%ED%84%B0-%EB%B9%84%EC%9A%A9%EA%B9%8C%EC%A7%80-%EC%B4%9D%EC%A0%95%EB%A6%AC
- https://gold-queen.com/entry/%EA%B0%84-%EC%A0%88%EC%A0%9C%EC%88%A0%EC%9D%B4%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EA%B0%84%EC%95%94-%EC%88%98%EC%88%A0-%EA%B0%80%EB%8A%A5-%EC%97%AC%EB%B6%80%EB%B6%80%ED%84%B0-%EB%B9%84%EC%9A%A9%EA%B9%8C%EC%A7%80-%EC%B4%9D%EC%A0%95%EB%A6%AC
- https://gold-queen.com/entry/%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%EB%A3%8C-%ED%99%98%EA%B8%89%EA%B8%88-%EC%A1%B0%ED%9A%8C-%EB%B0%8F-%EC%8B%A0%EC%B2%AD-%EB%B0%A9%EB%B2%95-%EB%82%98%EB%8F%84-%EB%AA%A8%EB%A5%B4%EB%8A%94-%EB%82%B4-%EB%8F%88-%EC%B0%BE%EB%8A%94-%EA%BF%80%ED%8C%81
- https://gold-queen.com/entry/%EA%B3%A0%EC%A3%BC%ED%8C%8C%EC%97%B4%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EA%B0%84%EC%95%94-%EC%B9%98%EB%A3%8C%EC%97%90%EC%84%9C-%EC%88%98%EC%88%A0-%EB%8C%80%EC%8B%A0-%EB%A7%8E%EC%9D%B4-%EC%82%AC%EC%9A%A9%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0%EB%8A%94
- https://gold-queen.com/entry/%EB%84%A4%EC%9D%B4%EB%B2%84%C2%B7%EC%B9%B4%EB%B1%85-%EC%95%B1%EC%9C%BC%EB%A1%9C-%EB%AA%A8%EB%B0%94%EC%9D%BC-%EC%8B%A0%EB%B6%84%EC%A6%9D-%EB%B0%9C%EA%B8%89-%EB%94%94%EC%A7%80%ED%84%B8-ID%EC%9D%98-%EB%AF%B8%EB%9E%98%EB%A5%BC-%EC%97%B4%EB%8B%A4
- https://gold-queen.com/entry/%EB%87%8C%EA%B2%BD%EC%83%89-%EC%B9%98%EB%A3%8C-%EA%B3%A8%EB%93%A0%ED%83%80%EC%9E%84%EC%9D%98-%EB%AA%A8%EB%93%A0-%EA%B2%83%EA%B3%BC-%EC%B5%9C%EC%8B%A0-%EC%8B%9C%EC%88%A0-%EC%9B%90%EB%A6%AC
- https://gold-queen.com/entry/%EB%8B%A4%EB%B9%88%EC%B9%98-%EB%A1%9C%EB%B4%87%EC%88%98%EC%88%A0-%EB%B9%84%EC%9A%A9%EB%B6%80%ED%84%B0-%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%EA%B3%BC-%EC%8B%A4%EC%86%90%EB%B3%B4%ED%97%98-%EC%A0%81%EC%9A%A9%EA%B9%8C%EC%A7%80-%ED%95%9C%EB%88%88%EC%97%90-%EB%B9%84%EA%B5%90%ED%95%98%EA%B8%B0
- https://gold-queen.com/entry/%EB%8F%88-%EA%B4%80%EB%A6%AC-%EC%9E%98%ED%95%98%EB%8A%94-%EB%B0%A9%EB%B2%95-%ED%8A%B9%EB%B3%84%ED%95%9C-%EC%9E%AC%ED%85%8C%ED%81%AC%EB%B3%B4%EB%8B%A4-%EC%A4%91%EC%9A%94%ED%95%9C-7%EA%B0%80%EC%A7%80-%EC%8A%B5%EA%B4%80
- https://gold-queen.com/entry/%EB%A9%B4%EC%97%AD%ED%95%AD%EC%95%94%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%ED%91%9C%EC%A0%81%ED%95%AD%EC%95%94%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%A4-%EC%B0%A8%EC%9D%B4%EA%B0%80-%EC%9E%88%EC%9D%84%EA%B9%8C
- https://gold-queen.com/entry/%EB%B3%B4%ED%97%98%EA%B8%88-%EC%B2%AD%EA%B5%AC%ED%95%98%EC%A7%80-%EC%95%8A%EC%9C%BC%EB%A9%B4-%EC%A0%95%EB%A7%90-%EC%82%AC%EB%9D%BC%EC%A7%88%EA%B9%8C-%EB%86%93%EC%B9%98%EA%B8%B0-%EC%89%AC%EC%9A%B4-%EB%B3%B4%ED%97%98%EA%B8%88-3%EB%85%84-%EA%B3%A8%EB%93%A0%ED%83%80%EC%9E%84-%EA%B4%80%EB%A6%AC%EB%B2%95
- https://gold-queen.com/entry/%EB%B3%B4%ED%97%98%EB%A3%8C-%EC%A4%84%EC%9D%B4%EB%8A%94-%EB%B0%A9%EB%B2%95-%EB%A7%A4%EB%8B%AC-%EC%83%88%EB%82%98%EA%B0%80%EB%8A%94-%EB%8F%88-20-%EC%95%84%EB%81%BC%EB%8A%94-%ED%98%84%EC%8B%A4-%EA%B0%80%EC%9D%B4%EB%93%9C
- https://gold-queen.com/entry/%EB%B3%B4%ED%97%98%EC%9D%80-%EB%A7%8E%EC%9D%80%EB%8D%B0-%EB%B3%B4%EC%9E%A5%EC%9D%B4-%EB%B6%80%EC%A1%B1%ED%95%9C-%EC%9D%B4%EC%9C%A0-%EC%A6%9D%EA%B6%8C-%EC%A0%90%EA%B2%80%EC%9D%B4-%ED%95%84%EC%9A%94%ED%95%9C-5%EA%B0%80%EC%A7%80-%EC%8B%A0%ED%98%B8
- https://gold-queen.com/entry/%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85%ED%95%A0-%EB%95%8C-%EA%B0%80%EC%9E%A5-%EB%A7%8E%EC%9D%B4-%ED%9B%84%ED%9A%8C%ED%95%98%EB%8A%94-5%EA%B0%80%EC%A7%80-%EC%9C%A0%ED%98%95%EA%B3%BC-%EC%98%AC%EB%B0%94%EB%A5%B8-%EB%B9%84%EA%B5%90-%EC%84%A0%ED%83%9D-%EB%B0%A9%EB%B2%95
- https://gold-queen.com/entry/%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%ED%9B%84-%ED%99%95%EC%9D%B8%ED%95%B4%EC%95%BC-%EB%82%98%EC%A4%91%EC%97%90-%ED%9B%84%ED%9A%8C-%EC%95%88-%ED%95%98%EB%8A%94-%ED%95%84%EC%88%98-%EC%B2%B4%ED%81%AC%EB%A6%AC%EC%8A%A4%ED%8A%B8
- https://gold-queen.com/entry/%EB%B3%B4%ED%97%98-%EB%A6%AC%EB%AA%A8%EB%8D%B8%EB%A7%81-%EB%82%98%EC%97%90%EA%B2%8C-%EC%A7%84%EC%A7%9C-%ED%95%84%EC%9A%94%ED%95%9C%EC%A7%80-%ED%99%95%EC%9D%B8%ED%95%98%EB%8A%94-3%EA%B0%80%EC%A7%80-%EA%B8%B0%EC%A4%80
- https://gold-queen.com/entry/%EB%B3%B4%ED%97%98-%EB%A7%8E%EC%9D%B4-%EA%B0%80%EC%9E%85%ED%95%9C-%EC%82%AC%EB%9E%8C%EB%B3%B4%EB%8B%A4-%EB%8D%94-%EC%9C%84%ED%97%98%ED%95%9C-%EC%9C%A0%ED%98%95-%EB%82%B4-%EB%B3%B4%ED%97%98-%EC%95%88%EC%A0%84%EB%8F%84-%EC%B2%B4%ED%81%AC%EB%B2%95
- https://gold-queen.com/entry/%EB%B3%B4%ED%97%98-%EB%B9%84%EA%B5%90-%EC%82%AC%EC%9D%B4%ED%8A%B8-%EC%88%9C%EC%9C%84%EC%9D%98-%ED%95%A8%EC%A0%95-2026%EB%85%84-%ED%98%84%EB%AA%85%ED%95%98%EA%B2%8C-%EA%B0%80%EC%9E%85%ED%95%98%EB%8A%94-3%EB%8B%A8%EA%B3%84-%EC%A0%84%EB%9E%B5
- https://gold-queen.com/entry/%EB%B3%B4%ED%97%98-%EC%84%A4%EA%B3%84%EC%82%AC-%EC%B6%94%EC%B2%9C-%EB%AF%BF%EC%96%B4%EB%8F%84-%EB%90%A0%EA%B9%8C-%EC%86%90%ED%95%B4-%EC%95%88-%EB%B3%B4%EB%8A%94-%EA%B0%80%EC%9E%85-%ED%8C%90%EB%8B%A8-%EA%B8%B0%EC%A4%80
- https://gold-queen.com/entry/%EB%B3%B4%ED%97%98-%ED%95%98%EB%82%98%EB%8F%84-%EC%97%86%EC%9C%BC%EB%A9%B4-%EC%A0%95%EB%A7%90-%EA%B4%9C%EC%B0%AE%EC%9D%84%EA%B9%8C-%ED%98%84%EC%8B%A4%EC%A0%81%EC%9D%B8-%EC%9C%A0%EC%A7%80-%ED%8C%90%EB%8B%A8-%EA%B8%B0%EC%A4%80
- https://gold-queen.com/entry/%EB%B3%B4%ED%97%98-%ED%95%B4%EC%A7%80-%ED%9B%84%ED%9A%8C%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0-5%EA%B0%80%EC%A7%80-%EC%84%B1%EA%B8%89%ED%95%9C-%EA%B2%B0%EC%A0%95%EC%9D%B4-%EB%B6%80%EB%A5%B4%EB%8A%94-%EA%B2%BD%EC%A0%9C%EC%A0%81-%EC%86%90%EC%8B%A4
- https://gold-queen.com/entry/%EB%B6%84%EB%AA%85-%EA%B1%B4%EA%B0%95%ED%95%9C%EB%8D%B0-%EC%99%9C-%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85%EC%9D%B4-%EC%95%88-%EB%90%A0%EA%B9%8C-2026%EB%85%84-%EC%95%94%EB%B3%B4%ED%97%98-%EC%8B%AC%EC%82%AC-%EA%B8%B0%EC%A4%80%EA%B3%BC-%EA%B0%80%EC%9E%85-%EA%B1%B0%EC%A0%88%EC%9D%98-%EC%8B%A4%EC%B2%B4-%EC%B4%9D%EC%A0%95%EB%A6%AC
- https://gold-queen.com/entry/%EB%B9%84%EB%A7%8C%EC%B9%98%EB%A3%8C%EC%A0%9C-%EC%B2%98%EB%B0%A9-%EB%82%98%EB%8A%94-%EC%9E%90%EA%B2%A9%EB%90%A0%EA%B9%8C-%EC%B5%9C%EC%8B%A0-%EA%B8%B0%EC%A4%80-%ED%95%9C%EB%88%88%EC%A0%95%EB%A6%AC
- https://gold-queen.com/entry/%EC%8B%A4%EB%B9%84%EB%B3%B4%ED%97%98%EC%9D%B4-%EC%9E%88%EB%8A%94%EB%8D%B0%EB%8F%84-%EB%B3%91%EC%9B%90%EB%B9%84%EA%B0%80-%EC%9E%90%EA%BE%B8-%EC%83%88%EB%8A%94-%EC%9D%B4%EC%9C%A0-5%EC%84%B8%EB%8C%80-%EC%8B%A4%EB%B9%84%EC%9D%98-%EB%B0%B0%EC%8B%A0
- https://gold-queen.com/entry/%EC%8B%A4%EB%B9%84%EB%B3%B4%ED%97%98-%EC%B2%AD%EA%B5%AC-%EB%A7%8E%EC%9D%B4-%ED%95%98%EB%A9%B4-%EC%A7%84%EC%A7%9C-%EB%B3%B4%ED%97%98%EB%A3%8C-%EC%98%A4%EB%A5%BC%EA%B9%8C
- https://gold-queen.com/entry/%EC%8B%A4%EB%B9%84%EB%B3%B4%ED%97%98-%ED%95%B4%EC%A7%80%ED%95%B4%EB%8F%84-%EB%90%A0%EA%B9%8C-%ED%9B%84%ED%9A%8C-%EC%97%86%EB%8A%94-%ED%8C%90%EB%8B%A8%EC%9D%84-%EC%9C%84%ED%95%9C-3%EA%B0%80%EC%A7%80-%EA%B8%B0%EC%A4%80
- https://gold-queen.com/entry/%EC%8B%A4%EC%86%90%EB%B3%B4%ED%97%98-%ED%95%98%EB%82%98%EB%A9%B4-%EC%B6%A9%EB%B6%84%ED%95%A0%EA%B9%8C-%EB%A7%8E%EC%9D%80-%EC%9D%B4%EB%93%A4%EC%9D%B4-%EA%B0%84%EA%B3%BC%ED%95%98%EB%8A%94-%EC%9C%84%ED%97%98%ED%95%9C-%EC%B0%A9%EA%B0%81
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98%EC%9D%B4-%EC%9E%88%EB%8A%94-%EC%A4%84%EB%8F%84-%EB%AA%B0%EB%9E%90%EB%8B%A4-%EC%83%9D%EA%B0%81%EB%B3%B4%EB%8B%A4-%EB%A7%8E%EC%9D%80-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%B4-%EB%86%93%EC%B9%98%EB%8A%94-%EC%88%A8%EC%9D%80-%EB%B3%B4%ED%97%98-%ED%99%95%EC%9D%B8%EB%B2%95-%EC%A6%9D%EA%B6%8C-%EB%B6%84%EC%84%9D-%EC%8B%A4%EC%A0%84-%EA%B0%80%EC%9D%B4%EB%93%9C
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%EA%B1%B0%EC%A0%88%EB%90%98%EB%8A%94-%EC%9D%B4%EC%9C%A0-7%EA%B0%80%EC%A7%80-%EA%B1%B4%EA%B0%95%ED%95%A0-%EB%95%8C-%EC%A4%80%EB%B9%84%ED%95%B4%EC%95%BC-%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%EC%8B%9C-%EC%A7%81%EC%97%85%EC%9D%B4-%EC%A4%91%EC%9A%94%ED%95%9C-%EC%9D%B4%EC%9C%A0-%EC%A7%81%EC%9E%A5%EC%9D%B8%C2%B7%EC%9E%90%EC%98%81%EC%97%85%EC%9E%90%C2%B7%ED%94%84%EB%A6%AC%EB%9E%9C%EC%84%9C%EA%B0%80-%EA%BC%AD-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-%EC%A0%90
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%EC%A0%84-%EA%B1%B4%EA%B0%95%EA%B2%80%EC%A7%84-%EB%A8%BC%EC%A0%80-%EB%B0%9B%EC%95%84%EC%95%BC-%ED%95%A0%EA%B9%8C-%EC%9D%98%EC%99%B8%EB%A1%9C-%EB%A7%8E%EC%9D%B4-%ED%8B%80%EB%A6%AC%EB%8A%94-%EC%A0%84%EB%9E%B5
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%ED%9B%84-%EB%B0%94%EB%A1%9C-%ED%95%B4%EC%A7%80%ED%95%98%EB%8A%94-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%B4-%EC%9D%98%EC%99%B8%EB%A1%9C-%EB%A7%8E%EC%9D%80-%EC%9D%B4%EC%9C%A0%EC%99%80-%ED%95%B4%EA%B2%B0-%EC%A0%84%EB%9E%B5
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%B1%EC%8B%A0%ED%98%95%EA%B3%BC-%EB%B9%84%EA%B0%B1%EC%8B%A0%ED%98%95-%EA%B0%80%EC%9E%85-%ED%9B%84%EC%97%90%EB%8F%84-%EA%BC%AD-%ED%99%95%EC%9D%B8%ED%95%B4%EC%95%BC-%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%B1%EC%8B%A0%ED%98%95-vs-%EB%B9%84%EA%B0%B1%EC%8B%A0%ED%98%95-10%EB%85%84-%EB%84%98%EA%B2%8C-%EC%9C%A0%EC%A7%80%ED%95%B4%EB%B3%B8-%EC%82%AC%EB%9E%8C%EC%9C%BC%EB%A1%9C%EC%84%9C-%EB%93%9C%EB%A6%AC%EB%8A%94-%ED%98%84%EC%8B%A4-%EC%A1%B0%EC%96%B8
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%A6%AC%EB%AA%A8%EB%8D%B8%EB%A7%81-%EA%B8%B0%EC%A1%B4-%EB%B3%B4%ED%97%98-%EB%B0%94%EA%BE%B8%EA%B8%B0-%EC%A0%84-%EA%BC%AD-%ED%99%95%EC%9D%B8%ED%95%B4%EC%95%BC-%ED%95%A0-6%EA%B0%80%EC%A7%80
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%A6%AC%EB%AA%A8%EB%8D%B8%EB%A7%81-%EB%AC%B4%EC%A1%B0%EA%B1%B4-%ED%95%B4%EC%95%BC-%ED%95%A0%EA%B9%8C-%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85%EC%9E%90%EA%B0%80-%EA%BC%AD-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-4%EA%B0%80%EC%A7%80-%EA%B8%B0%EC%A4%80
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%A9%B4%EC%B1%85%EA%B8%B0%EA%B0%84%EA%B3%BC-%EA%B0%90%EC%95%A1%EA%B8%B0%EA%B0%84-%EA%B0%80%EC%9E%85-%EC%A7%81%ED%9B%84-%EB%B3%B4%EC%9E%A5%EB%B0%9B%EC%9D%84-%EC%88%98-%EC%9E%88%EC%9D%84%EA%B9%8C
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%A9%B4%EC%B1%85%EA%B8%B0%EA%B0%84-%EA%B0%90%EC%95%A1%EA%B8%B0%EA%B0%84-%EB%82%B4%EC%9D%BC%EB%B6%80%ED%84%B0-%EB%8B%B9%EC%9E%A5-%EB%B3%B4%EC%9E%A5%EB%90%98%EC%A7%80-%EC%95%8A%EB%8A%94-%EC%88%A8%EA%B2%A8%EC%A7%84-%ED%95%A8%EC%A0%95
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%B3%B4%ED%97%98%EA%B8%88%EC%9D%B4-%EC%A7%80%EA%B8%89%EB%90%98%EC%A7%80-%EC%95%8A%EB%8A%94-%EA%B2%BD%EC%9A%B0%EB%8F%84-%EC%9E%88%EC%9D%84%EA%B9%8C-%EC%B2%AD%EA%B5%AC-%EC%A0%84-%EB%B0%98%EB%93%9C%EC%8B%9C-%EC%A0%90%EA%B2%80%ED%95%B4%EC%95%BC-%ED%95%A0-%EC%82%AC%ED%95%AD
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%B3%B4%ED%97%98%EA%B8%88-%EC%B2%AD%EA%B5%AC-%EA%B8%B0%EA%B0%84-%EC%96%B8%EC%A0%9C%EA%B9%8C%EC%A7%80-%EC%8B%A0%EC%B2%AD%ED%95%B4%EC%95%BC-%ED%95%A0%EA%B9%8C-%EB%86%93%EC%B9%98%EA%B8%B0-%EC%89%AC%EC%9A%B4-%EC%A4%91%EC%9A%94%ED%95%9C-%EA%B8%B0%EC%A4%80
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%B3%B4%ED%97%98%EB%A3%8C%EA%B0%80-%EA%B3%84%EC%86%8D-%EC%98%A4%EB%A5%B4%EB%8A%94-%EC%9D%B4%EC%9C%A0-%EA%B0%80%EC%9E%85%EC%9E%90%EB%8A%94-%EB%AC%B4%EC%97%87%EC%9D%84-%ED%99%95%EC%9D%B8%ED%95%B4%EC%95%BC-%ED%95%A0%EA%B9%8C-%EB%B3%B4%ED%97%98%EC%A6%9D%EA%B6%8C-%EB%B6%84%EC%84%9D-%EC%8B%A4%EC%A0%84-%EA%B0%80%EC%9D%B4%EB%93%9C
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%B3%B4%ED%97%98%EB%A3%8C%EA%B0%80-%EC%95%84%EA%B9%9D%EA%B2%8C-%EB%8A%90%EA%BB%B4%EC%A7%88-%EB%95%8C-%ED%95%B4%EC%A7%80-%EC%A0%84-%EB%B0%98%EB%93%9C%EC%8B%9C-%ED%99%95%EC%9D%B8%ED%95%B4%EC%95%BC-%ED%95%A0-7%EA%B0%80%EC%A7%80-%EA%B8%B0%EC%A4%80
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%B3%B4%ED%97%98%EC%A6%9D%EA%B6%8C-%EC%95%88-%EB%B3%B4%EB%8A%94-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%98-%EA%B3%B5%ED%86%B5%EC%A0%90-%EB%82%98%EC%A4%91%EC%97%90-%ED%9B%84%ED%9A%8C%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%B9%84%EA%B5%90-%EB%B3%B4%ED%97%98%EB%A3%8C%EB%B3%B4%EB%8B%A4-%EC%A7%84%EB%8B%A8%EA%B8%88%EC%9D%B4-%EC%A4%91%EC%9A%94%ED%95%9C-%EC%9D%B4%EC%9C%A0%EC%99%80-%EC%B2%B4%ED%81%AC%EB%A6%AC%EC%8A%A4%ED%8A%B8
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%88%98%EC%9D%B5%EC%9E%90-%EC%A7%80%EC%A0%95-%EA%B0%80%EC%A1%B1%EC%9D%98-%EB%AF%B8%EB%9E%98%EB%A5%BC-%EA%B2%B0%EC%A0%95%ED%95%98%EB%8A%94-%EB%A7%88%EC%A7%80%EB%A7%89-%ED%95%9C-%EC%A4%84%EC%9D%98-%EC%A4%91%EC%9A%94%EC%84%B1
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%9C%A0%EC%82%AC%EC%95%94-%EB%B3%B4%EC%9E%A5-%EC%99%9C-%EB%B3%B4%ED%97%98%EC%82%AC%EB%A7%88%EB%8B%A4-%EA%B8%88%EC%95%A1%EC%9D%B4-%EB%8B%A4%EB%A5%BC%EA%B9%8C
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%A4%91%EB%B3%B5%EA%B0%80%EC%9E%85-%EC%A7%84%EB%8B%A8%EA%B8%88%EB%8F%84-%EC%A4%91%EB%B3%B5%EC%9C%BC%EB%A1%9C-%EB%B0%9B%EC%9D%84-%EC%88%98-%EC%9E%88%EC%9D%84%EA%B9%8C-%EB%98%91%EB%98%91%ED%95%9C-%EA%B0%80%EC%9E%85-%EC%A0%84%EB%9E%B5
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%A4%91%EB%B3%B5-%EA%B0%80%EC%9E%85%ED%95%A0-%EB%95%8C-%EA%BC%AD-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-%ED%95%9C%EB%8F%84%EC%99%80-%ED%95%A8%EC%A0%95
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%A4%91%EB%B3%B5-%EA%B0%80%EC%9E%85-%EB%B3%B4%EC%9E%A5%EC%9D%B4-%EB%A7%8E%EC%9D%84%EC%88%98%EB%A1%9D-%EC%A2%8B%EC%9D%84%EA%B9%8C-%EA%B0%80%EC%9E%85-%EC%A0%84-%ED%95%84%EC%88%98-%EC%A0%90%EA%B2%80-%EB%A6%AC%EC%8A%A4%ED%8A%B8
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%A7%84%EB%8B%A8%EA%B8%88%EC%9D%80-%EC%96%B8%EC%A0%9C-%EC%A7%80%EA%B8%89%EB%90%A0%EA%B9%8C-%EB%B3%B4%ED%97%98%EA%B8%88-%EC%A7%80%EA%B8%89-%EC%8B%AC%EC%82%AC-%EC%A0%88%EC%B0%A8-%EC%89%BD%EA%B2%8C-%EC%9D%B4%ED%95%B4%ED%95%98%EA%B8%B0
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%A7%84%EB%8B%A8%EA%B8%88-%EC%96%BC%EB%A7%88%EA%B0%80-%EC%A0%81%EB%8B%B9%ED%95%A0%EA%B9%8C-%EA%B0%80%EC%9E%85-%EC%A0%84-%EB%B0%98%EB%93%9C%EC%8B%9C-%EA%B3%A0%EB%A0%A4%ED%95%A0-4%EA%B0%80%EC%A7%80-%EA%B8%B0%EC%A4%80
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%B2%AD%EA%B5%AC%ED%95%A0-%EB%95%8C-%EA%B0%80%EC%9E%A5-%EB%A7%8E%EC%9D%B4-%EC%8B%A4%EC%88%98%ED%95%98%EB%8A%94-5%EA%B0%80%EC%A7%80-%EC%98%88%EB%B0%A9%EB%B2%95
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%B2%AD%EA%B5%AC-%EC%84%9C%EB%A5%98-%EB%AF%B8%EB%A6%AC-%EC%95%8C%EC%95%84%EB%91%90%EB%A9%B4-%EB%B3%B4%ED%97%98%EA%B8%88-%EB%B0%9B%EC%9D%84-%EB%95%8C-%EB%8B%B9%ED%99%A9%ED%95%98%EC%A7%80-%EC%95%8A%EC%8A%B5%EB%8B%88%EB%8B%A4
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%B2%AD%EC%95%BD%EC%B2%A0%ED%9A%8C-%EA%B0%80%EB%8A%A5-%EA%B8%B0%EA%B0%84%EC%9D%80-%EA%B0%80%EC%9E%85-%ED%9B%84-%ED%9B%84%ED%9A%8C%ED%96%88%EB%8B%A4%EB%A9%B4-%EA%BC%AD-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-%EA%B6%8C%EB%A6%AC
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%ED%91%9C%EC%A0%81%ED%95%AD%EC%95%94%EC%B9%98%EB%A3%8C-%ED%8A%B9%EC%95%BD-%EB%AC%B4%EC%9E%91%EC%A0%95-%EA%B0%80%EC%9E%85-%EC%A0%84-%EB%B0%98%EB%93%9C%EC%8B%9C-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-3%EA%B0%80%EC%A7%80-%EC%A7%84%EC%8B%A4
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%ED%95%B4%EC%A7%80%ED%95%98%EA%B3%A0-%EC%83%88%EB%A1%9C-%EA%B0%80%EC%9E%85%ED%95%98%EB%A9%B4-%EB%8D%94-%EC%A2%8B%EC%9D%84%EA%B9%8C-%EB%A7%8E%EC%9D%80-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%B4-%EC%B0%A9%EA%B0%81%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0-%EC%8B%A4%EC%A0%84-%EC%A0%90%EA%B2%80-%EA%B0%80%EC%9D%B4%EB%93%9C
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%ED%95%B4%EC%A7%80%ED%99%98%EA%B8%89%EA%B8%88-%ED%95%B4%EC%A7%80-%EC%A0%84-%EA%BC%AD-%ED%99%95%EC%9D%B8%ED%95%B4%EC%95%BC-%ED%95%A0-7%EA%B0%80%EC%A7%80-%EC%A7%84%EC%8B%A4
- https://gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-20%EB%85%84%EB%82%A9-vs-30%EB%85%84%EB%82%A9-10%EB%85%84-%EC%B0%A8-%EC%9E%AC%EB%AC%B4-%EC%84%A4%EA%B3%84%EC%82%AC%EA%B0%80-%EC%A0%84%ED%95%98%EB%8A%94-%EA%B2%B0%EC%A0%95%EC%9D%98-%EA%B8%B0%EC%88%A0
- https://gold-queen.com/entry/%EC%95%94-%EB%87%8C-%EC%8B%AC%EC%9E%A5-%EC%A7%88%ED%99%98-%EC%B9%98%EB%A3%8C%EB%B9%84-%EB%B3%B4%ED%97%98-%ED%95%B5%EC%8B%AC-%EB%B9%84%EA%B5%90%EC%99%80-%ED%98%84%EB%AA%85%ED%95%9C-%EA%B0%80%EC%9E%85-%EC%9A%94%EB%A0%B9
- https://gold-queen.com/entry/%EC%95%94-%EC%B9%98%EB%A3%8C-%ED%9B%84-%EB%B3%B4%ED%97%98%EA%B8%88-%EC%B2%AD%EA%B5%AC-%EC%A7%84%EB%8B%A8%EB%B9%84%EB%B6%80%ED%84%B0-%EC%88%98%EC%88%A0%EB%B9%84%EA%B9%8C%EC%A7%80-%EA%BC%AD-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-%ED%95%B5%EC%8B%AC-%ED%8F%AC%EC%9D%B8%ED%8A%B8
- https://gold-queen.com/entry/%EC%95%A1%EC%B2%B4%EC%83%9D%EA%B2%80%EC%9D%B4%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%A1%B0%EC%A7%81%EA%B2%80%EC%82%AC%EC%99%80-%EC%96%B4%EB%96%BB%EA%B2%8C-%EB%8B%A4%EB%A5%BC%EA%B9%8C-%EC%B5%9C%EC%8B%A0-%EC%95%94-%EC%A7%84%EB%8B%A8-%EA%B8%B0%EC%88%A0-%ED%95%B5%EC%8B%AC-%EC%A0%95%EB%A6%AC
- https://gold-queen.com/entry/%EC%96%91%EC%84%B1%EC%9E%90%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%A4%91%EC%9E%85%EC%9E%90%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%A4-%EC%B0%A8%EC%9D%B4%EA%B0%80-%EC%9E%88%EC%9D%84%EA%B9%8C
- https://gold-queen.com/entry/%EC%9C%A0%EB%B3%91%EC%9E%90-%EC%95%94%EB%B3%B4%ED%97%98-%EC%9D%BC%EB%B0%98-%EC%95%94%EB%B3%B4%ED%97%98%EA%B3%BC-%EC%B0%A8%EC%9D%B4%EC%99%80-%EA%B0%80%EC%9E%85-%EC%A0%84-%ED%95%84%EC%88%98-%EC%B2%B4%ED%81%AC%EB%A6%AC%EC%8A%A4%ED%8A%B8-5%EA%B0%80%EC%A7%80
- https://gold-queen.com/entry/%EC%9E%90%EB%85%80-%EC%95%94%EB%B3%B4%ED%97%98-%EA%B3%A0%EB%AF%BC-%EB%81%9D-10%EB%85%84-%EC%B0%A8-%EB%B6%80%EB%AA%A8%EA%B0%80-%EC%95%8C%EB%A0%A4%EC%A3%BC%EB%8A%94-%EC%8B%A4%ED%8C%A8-%EC%97%86%EB%8A%94-%EC%84%A4%EA%B3%84-%EA%B0%80%EC%9D%B4%EB%93%9C
- https://gold-queen.com/entry/%EC%A4%91%EC%9E%85%EC%9E%90%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%9D%BC%EB%B0%98-%EB%B0%A9%EC%82%AC%EC%84%A0%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%A4-%EC%B0%A8%EC%9D%B4%EA%B0%80-%EC%9E%88%EC%9D%84%EA%B9%8C
- https://gold-queen.com/entry/%ED%86%B5%EC%9E%A5%EC%97%90-%EB%8F%88%EC%9D%B4-%EC%95%88-%EB%AA%A8%EC%9D%B4%EB%8A%94-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%98-%EC%86%8C%EB%B9%84-%EC%8A%B5%EA%B4%80-5%EA%B0%80%EC%A7%80
- https://gold-queen.com/entry/%F0%9F%93%A2-%EB%B6%80%EB%AA%A8%EB%8B%98-%EB%B3%B4%ED%97%98-%EC%9E%90%EB%85%80%EA%B0%80-%EA%BC%AD-%ED%99%95%EC%9D%B8%ED%95%B4%EC%95%BC-%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0-2026%EB%85%84-%EC%B5%9C%EC%8B%A0%ED%8C%90
- https://gold-queen.com/entry/20%EB%8C%80%EC%9D%B8%EB%8D%B0-%EB%B2%8C%EC%8D%A8-%EC%95%94%EB%B3%B4%ED%97%98%EC%9D%B4-%ED%95%84%EC%9A%94%ED%95%A0%EA%B9%8C-%EC%A0%8A%EC%9D%80-%EC%82%AC%ED%9A%8C%EC%B4%88%EB%85%84%EC%83%9D%EC%9D%84-%EC%9C%84%ED%95%9C-%EA%B0%80%EC%84%B1%EB%B9%84-%EC%95%94%EB%B3%B4%ED%97%98-%EC%84%A4%EA%B3%84-%EC%A0%84%EB%9E%B5
- https://gold-queen.com/entry/2026-%ED%86%B5%ED%95%A9%ED%8C%90-RIA-%EB%85%B8%ED%9B%84%ED%88%AC%EC%9E%90%EA%B3%84%EC%A2%8C-%EC%99%84%EB%B2%BD-%EC%A0%95%EB%B3%B5-%EA%B0%80%EC%9D%B4%EB%93%9C-%EA%B8%B0%EC%B4%88%EB%B6%80%ED%84%B0-%EC%8B%A4%EC%A0%84-%EB%A7%A4%EB%8F%84-%EC%A0%84%EB%9E%B5%EA%B9%8C%EC%A7%80-5%EB%B6%80%EC%9E%91-%EC%B4%9D%EC%A0%95%EB%A6%AC
- https://gold-queen.com/entry/30%EB%8C%80-%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85%EC%9E%90-%EA%B0%80%EC%9E%A5-%EB%A7%8E%EC%9D%B4-%ED%9B%84%ED%9A%8C%ED%95%98%EB%8A%94-%EC%84%A0%ED%83%9D-5%EA%B0%80%EC%A7%80%EB%8A%94-2026%EB%85%84%ED%8C%90-%EB%B3%B4%EC%9E%A5-%EC%A0%90%EA%B2%80-%EA%B0%80%EC%9D%B4%EB%93%9C
- https://gold-queen.com/entry/ADC-%ED%95%AD%EC%95%94%EC%A0%9C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EB%A9%B0-%EA%B8%B0%EC%A1%B4-%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%BB%EA%B2%8C-%EB%8B%A4%EB%A5%BC%EA%B9%8C%EC%9A%94
- https://gold-queen.com/entry/CAR-T-%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%ED%98%88%EC%95%A1%EC%95%94-%EC%B9%98%EB%A3%8C-%EA%B3%BC%EC%A0%95%EA%B3%BC-%EB%B9%84%EC%9A%A9%EC%9D%84-%EC%A4%84%EC%9D%B4%EB%8A%94-%EB%B0%A9%EB%B2%95%EC%9D%80
- https://gold-queen.com/entry/CMA-%ED%86%B5%EC%9E%A5%EC%9D%B4%EB%9E%80-%EC%B4%88%EB%B3%B4%EC%9E%90%EB%8F%84-%EC%9D%B4%ED%95%B4%ED%95%98%EB%8A%94-%EC%99%84%EB%B2%BD-%EC%A0%95%EB%A6%AC-2026%EB%85%84-%EC%8B%A4%EC%A0%84-%ED%99%9C%EC%9A%A9%EB%B2%95

</details>

#### (gq-2) 형식 깨진 링크(주소에 `)`·공백 포함) — 42건

| 글 제목 | 글 URL | 깨진 URL | 상태 |
|---|---|---|---:|
| 전기요금 연체도 신용회복 가능! 2025년 9월19일부터 달라집니다 | https://gq.gold-queen.com/entry/%EC%A0%84%EA%B8%B0%EC%9A%94%EA%B8%88-%EC%97%B0%EC%B2%B4%EB%8F%84-%EC%8B%A0%EC%9A%A9%ED%9A%8C%EB%B3%B5-%EA%B0%80%EB%8A%A5-2025%EB%85%84-9%EC%9B%9419%EC%9D%BC%EB%B6%80%ED%84%B0-%EB%8B%AC%EB%9D%BC%EC%A7%91%EB%8B%88%EB%8B%A4 | http://www.ccrs.or.xn--kr)-k94n91q/ | None |
| "30대 암보험 가입자, 가장 많이 후회하는 선택 5가지는?" 2026년판 보장… | https://gq.gold-queen.com/entry/30%EB%8C%80-%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85%EC%9E%90-%EA%B0%80%EC%9E%A5-%EB%A7%8E%EC%9D%B4-%ED%9B%84%ED%9A%8C%ED%95%98%EB%8A%94-%EC%84%A0%ED%83%9D-5%EA%B0%80%EC%A7%80%EB%8A%94-2026%EB%85%84%ED%8C%90-%EB%B3%B4%EC%9E%A5-%EC%A0%90%EA%B2%80-%EA%B0%80%EC%9D%B4%EB%93%9C | https://cont.insure.or.kr) | None |
| "30대 암보험 가입자, 가장 많이 후회하는 선택 5가지는?" 2026년판 보장… | https://gq.gold-queen.com/entry/30%EB%8C%80-%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85%EC%9E%90-%EA%B0%80%EC%9E%A5-%EB%A7%8E%EC%9D%B4-%ED%9B%84%ED%9A%8C%ED%95%98%EB%8A%94-%EC%84%A0%ED%83%9D-5%EA%B0%80%EC%A7%80%EB%8A%94-2026%EB%85%84%ED%8C%90-%EB%B3%B4%EC%9E%A5-%EC%A0%90%EA%B2%80-%EA%B0%80%EC%9D%B4%EB%93%9C | https://fine.fss.or.kr) | None |
| "20대인데 벌써 암보험이 필요할까?" 젊은 사회초년생을 위한 가성비 암보험 설… | https://gq.gold-queen.com/entry/20%EB%8C%80%EC%9D%B8%EB%8D%B0-%EB%B2%8C%EC%8D%A8-%EC%95%94%EB%B3%B4%ED%97%98%EC%9D%B4-%ED%95%84%EC%9A%94%ED%95%A0%EA%B9%8C-%EC%A0%8A%EC%9D%80-%EC%82%AC%ED%9A%8C%EC%B4%88%EB%85%84%EC%83%9D%EC%9D%84-%EC%9C%84%ED%95%9C-%EA%B0%80%EC%84%B1%EB%B9%84-%EC%95%94%EB%B3%B4%ED%97%98-%EC%84%A4%EA%B3%84-%EC%A0%84%EB%9E%B5 | https://fine.fss.or.kr) | None |
| 암보험 중복가입, 진단금도 중복으로 받을 수 있을까? 똑똑한 가입 전략 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%A4%91%EB%B3%B5%EA%B0%80%EC%9E%85-%EC%A7%84%EB%8B%A8%EA%B8%88%EB%8F%84-%EC%A4%91%EB%B3%B5%EC%9C%BC%EB%A1%9C-%EB%B0%9B%EC%9D%84-%EC%88%98-%EC%9E%88%EC%9D%84%EA%B9%8C-%EB%98%91%EB%98%91%ED%95%9C-%EA%B0%80%EC%9E%85-%EC%A0%84%EB%9E%B5 | https://fine.fss.or.kr) | None |
| 암보험 리모델링, 무조건 해야 할까? 보험 가입자가 꼭 알아야 할 4가지 기준 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%A6%AC%EB%AA%A8%EB%8D%B8%EB%A7%81-%EB%AC%B4%EC%A1%B0%EA%B1%B4-%ED%95%B4%EC%95%BC-%ED%95%A0%EA%B9%8C-%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85%EC%9E%90%EA%B0%80-%EA%BC%AD-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-4%EA%B0%80%EC%A7%80-%EA%B8%B0%EC%A4%80 | https://fine.fss.or.kr) | None |
| 암보험 가입 후 후회하는 사람들의 공통점 5가지와 똑똑한 점검법 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%ED%9B%84-%ED%9B%84%ED%9A%8C%ED%95%98%EB%8A%94-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%98-%EA%B3%B5%ED%86%B5%EC%A0%90-5%EA%B0%80%EC%A7%80%EC%99%80-%EB%98%91%EB%98%91%ED%95%9C-%EC%A0%90%EA%B2%80%EB%B2%95 | https://fine.fss.or.kr) | None |
| 암보험 수익자 지정, 가족의 미래를 결정하는 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%88%98%EC%9D%B5%EC%9E%90-%EC%A7%80%EC%A0%95-%EA%B0%80%EC%A1%B1%EC%9D%98-%EB%AF%B8%EB%9E%98%EB%A5%BC-%EA%B2%B0%EC%A0%95%ED%95%98%EB%8A%94-%EB%A7%88%EC%A7%80%EB%A7%89-%ED%95%9C-%EC%A4%84%EC%9D%98-%EC%A4%91%EC%9A%94%EC%84%B1 | https://fine.fss.or.kr)나 | None |
| 양성자치료란 무엇이고 중입자치료와 어떤 차이가 있을까? | https://gq.gold-queen.com/entry/%EC%96%91%EC%84%B1%EC%9E%90%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%A4%91%EC%9E%85%EC%9E%90%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%A4-%EC%B0%A8%EC%9D%B4%EA%B0%80-%EC%9E%88%EC%9D%84%EA%B9%8C | https://health.kdca.go.kr) | None |
| 다빈치 로봇수술 비용부터 건강보험과 실손보험 적용까지 한눈에 비교하기 | https://gq.gold-queen.com/entry/%EB%8B%A4%EB%B9%88%EC%B9%98-%EB%A1%9C%EB%B4%87%EC%88%98%EC%88%A0-%EB%B9%84%EC%9A%A9%EB%B6%80%ED%84%B0-%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%EA%B3%BC-%EC%8B%A4%EC%86%90%EB%B3%B4%ED%97%98-%EC%A0%81%EC%9A%A9%EA%B9%8C%EC%A7%80-%ED%95%9C%EB%88%88%EC%97%90-%EB%B9%84%EA%B5%90%ED%95%98%EA%B8%B0 | https://health.kdca.go.kr) | None |
| 중입자치료란 무엇이고 일반 방사선치료와 어떤 차이가 있을까? | https://gq.gold-queen.com/entry/%EC%A4%91%EC%9E%85%EC%9E%90%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%9D%BC%EB%B0%98-%EB%B0%A9%EC%82%AC%EC%84%A0%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%A4-%EC%B0%A8%EC%9D%B4%EA%B0%80-%EC%9E%88%EC%9D%84%EA%B9%8C | https://health.kdca.go.kr) | None |
| CAR-T 치료란 무엇이고 혈액암 치료 과정과 비용을 줄이는 방법은? | https://gq.gold-queen.com/entry/CAR-T-%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%ED%98%88%EC%95%A1%EC%95%94-%EC%B9%98%EB%A3%8C-%EA%B3%BC%EC%A0%95%EA%B3%BC-%EB%B9%84%EC%9A%A9%EC%9D%84-%EC%A4%84%EC%9D%B4%EB%8A%94-%EB%B0%A9%EB%B2%95%EC%9D%80 | https://health.kdca.go.kr) | None |
| 면역항암치료란 무엇이고 표적항암치료와 어떤 차이가 있을까? | https://gq.gold-queen.com/entry/%EB%A9%B4%EC%97%AD%ED%95%AD%EC%95%94%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%ED%91%9C%EC%A0%81%ED%95%AD%EC%95%94%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%A4-%EC%B0%A8%EC%9D%B4%EA%B0%80-%EC%9E%88%EC%9D%84%EA%B9%8C | https://health.kdca.go.kr) | None |
| 액체생검이란 무엇이고 조직검사와 어떻게 다를까? 최신 암 진단 기술 핵심 정리 | https://gq.gold-queen.com/entry/%EC%95%A1%EC%B2%B4%EC%83%9D%EA%B2%80%EC%9D%B4%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%A1%B0%EC%A7%81%EA%B2%80%EC%82%AC%EC%99%80-%EC%96%B4%EB%96%BB%EA%B2%8C-%EB%8B%A4%EB%A5%BC%EA%B9%8C-%EC%B5%9C%EC%8B%A0-%EC%95%94-%EC%A7%84%EB%8B%A8-%EA%B8%B0%EC%88%A0-%ED%95%B5%EC%8B%AC-%EC%A0%95%EB%A6%AC | https://health.kdca.go.kr) | None |
| 암보험 가입 후 바로 해지하는 사람들이 의외로 많은 이유와 해결 전략 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%ED%9B%84-%EB%B0%94%EB%A1%9C-%ED%95%B4%EC%A7%80%ED%95%98%EB%8A%94-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%B4-%EC%9D%98%EC%99%B8%EB%A1%9C-%EB%A7%8E%EC%9D%80-%EC%9D%B4%EC%9C%A0%EC%99%80-%ED%95%B4%EA%B2%B0-%EC%A0%84%EB%9E%B5 | https://health.kdca.go.kr) | None |
| 유병자 암보험, 일반 암보험과 차이와 가입 전 필수 체크리스트 5가지 | https://gq.gold-queen.com/entry/%EC%9C%A0%EB%B3%91%EC%9E%90-%EC%95%94%EB%B3%B4%ED%97%98-%EC%9D%BC%EB%B0%98-%EC%95%94%EB%B3%B4%ED%97%98%EA%B3%BC-%EC%B0%A8%EC%9D%B4%EC%99%80-%EA%B0%80%EC%9E%85-%EC%A0%84-%ED%95%84%EC%88%98-%EC%B2%B4%ED%81%AC%EB%A6%AC%EC%8A%A4%ED%8A%B8-5%EA%B0%80%EC%A7%80 | https://health.kdca.go.kr) | None |
| 고혈압·당뇨가 있어도 암보험 가입 가능할까? 가장 많이 묻는 질문 총정리 | https://gq.gold-queen.com/entry/%EA%B3%A0%ED%98%88%EC%95%95%C2%B7%EB%8B%B9%EB%87%A8%EA%B0%80-%EC%9E%88%EC%96%B4%EB%8F%84-%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%EA%B0%80%EB%8A%A5%ED%95%A0%EA%B9%8C-%EA%B0%80%EC%9E%A5-%EB%A7%8E%EC%9D%B4-%EB%AC%BB%EB%8A%94-%EC%A7%88%EB%AC%B8-%EC%B4%9D%EC%A0%95%EB%A6%AC | https://health.kdca.go.kr)에서 | None |
| 암보험 청약철회 가능 기간은? 가입 후 후회했다면 꼭 알아야 할 권리 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%B2%AD%EC%95%BD%EC%B2%A0%ED%9A%8C-%EA%B0%80%EB%8A%A5-%EA%B8%B0%EA%B0%84%EC%9D%80-%EA%B0%80%EC%9E%85-%ED%9B%84-%ED%9B%84%ED%9A%8C%ED%96%88%EB%8B%A4%EB%A9%B4-%EA%BC%AD-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-%EA%B6%8C%EB%A6%AC | https://pub.klia.or.kr) | None |
| 간 절제술이란 무엇이고 간암 수술 가능 여부부터 비용까지 총정리 | https://gq.gold-queen.com/entry/%EA%B0%84-%EC%A0%88%EC%A0%9C%EC%88%A0%EC%9D%B4%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EA%B0%84%EC%95%94-%EC%88%98%EC%88%A0-%EA%B0%80%EB%8A%A5-%EC%97%AC%EB%B6%80%EB%B6%80%ED%84%B0-%EB%B9%84%EC%9A%A9%EA%B9%8C%EC%A7%80-%EC%B4%9D%EC%A0%95%EB%A6%AC | https://www.cancer.go.kr) | None |
| 간암 색전술(TACE)이란 무엇이고 시술 과정부터 비용까지 총정리 | https://gq.gold-queen.com/entry/%EA%B0%84%EC%95%94-%EC%83%89%EC%A0%84%EC%88%A0TACE%EC%9D%B4%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%8B%9C%EC%88%A0-%EA%B3%BC%EC%A0%95%EB%B6%80%ED%84%B0-%EB%B9%84%EC%9A%A9%EA%B9%8C%EC%A7%80-%EC%B4%9D%EC%A0%95%EB%A6%AC | https://www.cancer.go.kr) | None |
| 고주파열치료란 무엇이고 간암 치료에서 수술 대신 많이 사용하는 이유는? | https://gq.gold-queen.com/entry/%EA%B3%A0%EC%A3%BC%ED%8C%8C%EC%97%B4%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EA%B0%84%EC%95%94-%EC%B9%98%EB%A3%8C%EC%97%90%EC%84%9C-%EC%88%98%EC%88%A0-%EB%8C%80%EC%8B%A0-%EB%A7%8E%EC%9D%B4-%EC%82%AC%EC%9A%A9%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0%EB%8A%94 | https://www.cancer.go.kr) | None |
| 양성자치료란 무엇이고 중입자치료와 어떤 차이가 있을까? | https://gq.gold-queen.com/entry/%EC%96%91%EC%84%B1%EC%9E%90%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%A4%91%EC%9E%85%EC%9E%90%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%A4-%EC%B0%A8%EC%9D%B4%EA%B0%80-%EC%9E%88%EC%9D%84%EA%B9%8C | https://www.cancer.go.kr) | None |
| 다빈치 로봇수술 비용부터 건강보험과 실손보험 적용까지 한눈에 비교하기 | https://gq.gold-queen.com/entry/%EB%8B%A4%EB%B9%88%EC%B9%98-%EB%A1%9C%EB%B4%87%EC%88%98%EC%88%A0-%EB%B9%84%EC%9A%A9%EB%B6%80%ED%84%B0-%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%EA%B3%BC-%EC%8B%A4%EC%86%90%EB%B3%B4%ED%97%98-%EC%A0%81%EC%9A%A9%EA%B9%8C%EC%A7%80-%ED%95%9C%EB%88%88%EC%97%90-%EB%B9%84%EA%B5%90%ED%95%98%EA%B8%B0 | https://www.cancer.go.kr) | None |
| 중입자치료란 무엇이고 일반 방사선치료와 어떤 차이가 있을까? | https://gq.gold-queen.com/entry/%EC%A4%91%EC%9E%85%EC%9E%90%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%9D%BC%EB%B0%98-%EB%B0%A9%EC%82%AC%EC%84%A0%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%A4-%EC%B0%A8%EC%9D%B4%EA%B0%80-%EC%9E%88%EC%9D%84%EA%B9%8C | https://www.cancer.go.kr) | None |
| CAR-T 치료란 무엇이고 혈액암 치료 과정과 비용을 줄이는 방법은? | https://gq.gold-queen.com/entry/CAR-T-%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%ED%98%88%EC%95%A1%EC%95%94-%EC%B9%98%EB%A3%8C-%EA%B3%BC%EC%A0%95%EA%B3%BC-%EB%B9%84%EC%9A%A9%EC%9D%84-%EC%A4%84%EC%9D%B4%EB%8A%94-%EB%B0%A9%EB%B2%95%EC%9D%80 | https://www.cancer.go.kr) | None |
| 면역항암치료란 무엇이고 표적항암치료와 어떤 차이가 있을까? | https://gq.gold-queen.com/entry/%EB%A9%B4%EC%97%AD%ED%95%AD%EC%95%94%EC%B9%98%EB%A3%8C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%ED%91%9C%EC%A0%81%ED%95%AD%EC%95%94%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%A4-%EC%B0%A8%EC%9D%B4%EA%B0%80-%EC%9E%88%EC%9D%84%EA%B9%8C | https://www.cancer.go.kr) | None |
| 액체생검이란 무엇이고 조직검사와 어떻게 다를까? 최신 암 진단 기술 핵심 정리 | https://gq.gold-queen.com/entry/%EC%95%A1%EC%B2%B4%EC%83%9D%EA%B2%80%EC%9D%B4%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EA%B3%A0-%EC%A1%B0%EC%A7%81%EA%B2%80%EC%82%AC%EC%99%80-%EC%96%B4%EB%96%BB%EA%B2%8C-%EB%8B%A4%EB%A5%BC%EA%B9%8C-%EC%B5%9C%EC%8B%A0-%EC%95%94-%EC%A7%84%EB%8B%A8-%EA%B8%B0%EC%88%A0-%ED%95%B5%EC%8B%AC-%EC%A0%95%EB%A6%AC | https://www.cancer.go.kr) | None |
| 암보험 가입 후 바로 해지하는 사람들이 의외로 많은 이유와 해결 전략 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%ED%9B%84-%EB%B0%94%EB%A1%9C-%ED%95%B4%EC%A7%80%ED%95%98%EB%8A%94-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%B4-%EC%9D%98%EC%99%B8%EB%A1%9C-%EB%A7%8E%EC%9D%80-%EC%9D%B4%EC%9C%A0%EC%99%80-%ED%95%B4%EA%B2%B0-%EC%A0%84%EB%9E%B5 | https://www.fss.or.kr) | None |
| 유병자 암보험, 일반 암보험과 차이와 가입 전 필수 체크리스트 5가지 | https://gq.gold-queen.com/entry/%EC%9C%A0%EB%B3%91%EC%9E%90-%EC%95%94%EB%B3%B4%ED%97%98-%EC%9D%BC%EB%B0%98-%EC%95%94%EB%B3%B4%ED%97%98%EA%B3%BC-%EC%B0%A8%EC%9D%B4%EC%99%80-%EA%B0%80%EC%9E%85-%EC%A0%84-%ED%95%84%EC%88%98-%EC%B2%B4%ED%81%AC%EB%A6%AC%EC%8A%A4%ED%8A%B8-5%EA%B0%80%EC%A7%80 | https://www.fss.or.kr) | None |
| 보험 가입 전 설계사가 절대 말해주지 않는 핵심 비밀 | https://gq.gold-queen.com/entry/%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%EC%A0%84-%EC%84%A4%EA%B3%84%EC%82%AC%EA%B0%80-%EC%A0%88%EB%8C%80-%EB%A7%90%ED%95%B4%EC%A3%BC%EC%A7%80-%EC%95%8A%EB%8A%94-%ED%95%B5%EC%8B%AC-%EB%B9%84%EB%B0%80 | https://www.fss.or.kr) | None |
| 암보험 가입 후 뒤늦게 후회하는 결정적인 순간들 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%ED%9B%84-%EB%92%A4%EB%8A%A6%EA%B2%8C-%ED%9B%84%ED%9A%8C%ED%95%98%EB%8A%94-%EA%B2%B0%EC%A0%95%EC%A0%81%EC%9D%B8-%EC%88%9C%EA%B0%84%EB%93%A4 | https://www.fss.or.kr) | None |
| 실비보험이 있는데도 병원비가 자꾸 새는 이유, 5세대 실비의 배신 | https://gq.gold-queen.com/entry/%EC%8B%A4%EB%B9%84%EB%B3%B4%ED%97%98%EC%9D%B4-%EC%9E%88%EB%8A%94%EB%8D%B0%EB%8F%84-%EB%B3%91%EC%9B%90%EB%B9%84%EA%B0%80-%EC%9E%90%EA%BE%B8-%EC%83%88%EB%8A%94-%EC%9D%B4%EC%9C%A0-5%EC%84%B8%EB%8C%80-%EC%8B%A4%EB%B9%84%EC%9D%98-%EB%B0%B0%EC%8B%A0 | https://www.fss.or.kr) | None |
| 실비보험이 있는데도 병원비가 자꾸 새는 이유, 5세대 실비의 배신 | https://gq.gold-queen.com/entry/%EC%8B%A4%EB%B9%84%EB%B3%B4%ED%97%98%EC%9D%B4-%EC%9E%88%EB%8A%94%EB%8D%B0%EB%8F%84-%EB%B3%91%EC%9B%90%EB%B9%84%EA%B0%80-%EC%9E%90%EA%BE%B8-%EC%83%88%EB%8A%94-%EC%9D%B4%EC%9C%A0-5%EC%84%B8%EB%8C%80-%EC%8B%A4%EB%B9%84%EC%9D%98-%EB%B0%B0%EC%8B%A0 | https://www.hira.or.kr) | None |
| 2025 민생회복 소비쿠폰, 알림까지 자동으로! ‘국민비서 구삐’로 꼭 챙기세요 | https://gq.gold-queen.com/entry/2025-%EB%AF%BC%EC%83%9D%ED%9A%8C%EB%B3%B5-%EC%86%8C%EB%B9%84%EC%BF%A0%ED%8F%B0-%EC%95%8C%EB%A6%BC%EA%B9%8C%EC%A7%80-%EC%9E%90%EB%8F%99%EC%9C%BC%EB%A1%9C-%E2%80%98%EA%B5%AD%EB%AF%BC%EB%B9%84%EC%84%9C-%EA%B5%AC%EC%82%90%E2%80%99%EB%A1%9C-%EA%BC%AD-%EC%B1%99%EA%B8%B0%EC%84%B8%EC%9A%94 | https://www.ips.go.kr)에서 | None |
| 암보험 중복가입, 진단금도 중복으로 받을 수 있을까? 똑똑한 가입 전략 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EC%A4%91%EB%B3%B5%EA%B0%80%EC%9E%85-%EC%A7%84%EB%8B%A8%EA%B8%88%EB%8F%84-%EC%A4%91%EB%B3%B5%EC%9C%BC%EB%A1%9C-%EB%B0%9B%EC%9D%84-%EC%88%98-%EC%9E%88%EC%9D%84%EA%B9%8C-%EB%98%91%EB%98%91%ED%95%9C-%EA%B0%80%EC%9E%85-%EC%A0%84%EB%9E%B5 | https://www.klia.or.kr) | None |
| 암보험 리모델링, 무조건 해야 할까? 보험 가입자가 꼭 알아야 할 4가지 기준 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EB%A6%AC%EB%AA%A8%EB%8D%B8%EB%A7%81-%EB%AC%B4%EC%A1%B0%EA%B1%B4-%ED%95%B4%EC%95%BC-%ED%95%A0%EA%B9%8C-%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85%EC%9E%90%EA%B0%80-%EA%BC%AD-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-4%EA%B0%80%EC%A7%80-%EA%B8%B0%EC%A4%80 | https://www.klia.or.kr) | None |
| 암보험 가입 후 후회하는 사람들의 공통점 5가지와 똑똑한 점검법 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%ED%9B%84-%ED%9B%84%ED%9A%8C%ED%95%98%EB%8A%94-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%98-%EA%B3%B5%ED%86%B5%EC%A0%90-5%EA%B0%80%EC%A7%80%EC%99%80-%EB%98%91%EB%98%91%ED%95%9C-%EC%A0%90%EA%B2%80%EB%B2%95 | https://www.klia.or.kr) | None |
| 보험 가입 전 설계사가 절대 말해주지 않는 핵심 비밀 | https://gq.gold-queen.com/entry/%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%EC%A0%84-%EC%84%A4%EA%B3%84%EC%82%AC%EA%B0%80-%EC%A0%88%EB%8C%80-%EB%A7%90%ED%95%B4%EC%A3%BC%EC%A7%80-%EC%95%8A%EB%8A%94-%ED%95%B5%EC%8B%AC-%EB%B9%84%EB%B0%80 | https://www.klia.or.kr) | None |
| 암보험 가입 후 뒤늦게 후회하는 결정적인 순간들 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%ED%9B%84-%EB%92%A4%EB%8A%A6%EA%B2%8C-%ED%9B%84%ED%9A%8C%ED%95%98%EB%8A%94-%EA%B2%B0%EC%A0%95%EC%A0%81%EC%9D%B8-%EC%88%9C%EA%B0%84%EB%93%A4 | https://www.klia.or.kr) | None |
| 암보험 가입 후 바로 해지하는 사람들이 의외로 많은 이유와 해결 전략 | https://gq.gold-queen.com/entry/%EC%95%94%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85-%ED%9B%84-%EB%B0%94%EB%A1%9C-%ED%95%B4%EC%A7%80%ED%95%98%EB%8A%94-%EC%82%AC%EB%9E%8C%EB%93%A4%EC%9D%B4-%EC%9D%98%EC%99%B8%EB%A1%9C-%EB%A7%8E%EC%9D%80-%EC%9D%B4%EC%9C%A0%EC%99%80-%ED%95%B4%EA%B2%B0-%EC%A0%84%EB%9E%B5 | https://www.nhis.or.kr) | None |
| 유병자 암보험, 일반 암보험과 차이와 가입 전 필수 체크리스트 5가지 | https://gq.gold-queen.com/entry/%EC%9C%A0%EB%B3%91%EC%9E%90-%EC%95%94%EB%B3%B4%ED%97%98-%EC%9D%BC%EB%B0%98-%EC%95%94%EB%B3%B4%ED%97%98%EA%B3%BC-%EC%B0%A8%EC%9D%B4%EC%99%80-%EA%B0%80%EC%9E%85-%EC%A0%84-%ED%95%84%EC%88%98-%EC%B2%B4%ED%81%AC%EB%A6%AC%EC%8A%A4%ED%8A%B8-5%EA%B0%80%EC%A7%80 | https://www.nhis.or.kr) | None |
| ADC 항암제란 무엇이며 기존 치료와 어떻게 다를까요? | https://gq.gold-queen.com/entry/ADC-%ED%95%AD%EC%95%94%EC%A0%9C%EB%9E%80-%EB%AC%B4%EC%97%87%EC%9D%B4%EB%A9%B0-%EA%B8%B0%EC%A1%B4-%EC%B9%98%EB%A3%8C%EC%99%80-%EC%96%B4%EB%96%BB%EA%B2%8C-%EB%8B%A4%EB%A5%BC%EA%B9%8C%EC%9A%94 | https://www.nhis.or.kr/) | 404 |

#### (gq-3) 외부링크 HTTP 오류 — 3건

| 글 제목 | 글 URL | 외부링크 URL | 상태 | 앵커 |
|---|---|---|---:|---|
| [2025 최신] 고용보험 가입이력 조회, 1분 만에 끝내는 초간단 방법 | https://gq.gold-queen.com/entry/2025-%EC%B5%9C%EC%8B%A0-%EA%B3%A0%EC%9A%A9%EB%B3%B4%ED%97%98-%EA%B0%80%EC%9E%85%EC%9D%B4%EB%A0%A5-%EC%A1%B0%ED%9A%8C-1%EB%B6%84-%EB%A7%8C%EC%97%90-%EB%81%9D%EB%82%B4%EB%8A%94-%EC%B4%88%EA%B0%84%EB%8B%A8-%EB%B0%A9%EB%B2%95 | https://total.comwel.or.kr/ | 400 | total.comwel.or.kr |
| 프리랜서 보험 비교 추천, 직장인과 다른 필수 체크리스트 3가지 | https://gq.gold-queen.com/entry/%ED%94%84%EB%A6%AC%EB%9E%9C%EC%84%9C-%EB%B3%B4%ED%97%98-%EB%B9%84%EA%B5%90-%EC%B6%94%EC%B2%9C-%EC%A7%81%EC%9E%A5%EC%9D%B8%EA%B3%BC-%EB%8B%A4%EB%A5%B8-%ED%95%84%EC%88%98-%EC%B2%B4%ED%81%AC%EB%A6%AC%EC%8A%A4%ED%8A%B8-3%EA%B0%80%EC%A7%80 | https://www.comwel.or.kr | 400 | https://www.comwel.or.kr |
| [최신] 에어컨 청소 가격 총정리: 벽걸이·스탠드·시스템 비용 및 업체 선정 팁 | https://gq.gold-queen.com/entry/%EC%B5%9C%EC%8B%A0-%EC%97%90%EC%96%B4%EC%BB%A8-%EC%B2%AD%EC%86%8C-%EA%B0%80%EA%B2%A9-%EC%B4%9D%EC%A0%95%EB%A6%AC-%EB%B2%BD%EA%B1%B8%EC%9D%B4%C2%B7%EC%8A%A4%ED%83%A0%EB%93%9C%C2%B7%EC%8B%9C%EC%8A%A4%ED%85%9C-%EB%B9%84%EC%9A%A9-%EB%B0%8F-%EC%97%85%EC%B2%B4-%EC%84%A0%EC%A0%95-%ED%8C%81 | https://www.samsungsvc.co.kr | 502 | https://www.samsungsvc.co.kr |

#### (gq-4) 외부링크 접속 불가(연결실패·타임아웃) — 65건 · 고유 URL 20개 (확인 필요)

| 외부링크 URL | 오류 | 등장 글 수 |
|---|---|---:|
| https://www.knia.or.kr | timeout | 14 |
| https://www.kinfa.or.kr | timeout | 12 |
| https://www.credit4u.or.kr | 연결실패 | 6 |
| https://kpub.knia.or.kr | timeout | 5 |
| https://dis.kofia.or.kr | timeout | 4 |
| https://isa.kofia.or.kr/ | timeout | 3 |
| https://pub.klia.or.kr | 연결실패 | 3 |
| https://www.e-insmarket.or.kr/ | timeout | 3 |
| https://www.fosskorea.com/ | 연결실패 | 2 |
| https://www.megabox.co.kr | timeout | 2 |
| https://www.soletf.com/ | 연결실패 | 2 |
| https://dart.fss.or.kr | timeout | 1 |
| https://urbanharbor.co.kr/ | 연결실패 | 1 |
| https://www.cardio.or.kr | 연결실패 | 1 |
| https://www.century.co.kr | 연결실패 | 1 |
| https://www.e-gen.or.kr | 연결실패 | 1 |
| https://www.kinfa.or.kr/ | timeout | 1 |
| https://www.kofia.or.kr | timeout | 1 |
| https://www.nasdaq.com/ | timeout | 1 |
| https://www.seacruze.com/ | 연결실패 | 1 |

#### (gq-5) 확인 보류(403/429 봇 차단) — 35건 · 고유 URL 15개

| URL | 상태 | 등장 글 수 |
|---|---:|---:|
| https://www.tigeretf.com/ | 403 | 11 |
| https://www.spglobal.com/spdji/en/ | 403 | 4 |
| https://www.lottecinema.co.kr | 403 | 3 |
| https://www.tigeretf.com | 403 | 3 |
| https://www.cgv.co.kr | 403 | 2 |
| https://www.mayoclinic.org/ | 403 | 2 |
| https://www.spglobal.com/ | 403 | 2 |
| https://investor.vanguard.com | 403 | 1 |
| https://investor.vanguard.com/investor-resources-education/article/the-case-for-index-fund-investing | 403 | 1 |
| https://www.etf.com/ | 403 | 1 |
| https://www.heart.org/ | 403 | 1 |
| https://www.krx.co.kr/ | 403 | 1 |
| https://www.spglobal.com | 403 | 1 |
| https://www.stroke.org/ | 403 | 1 |
| https://www.vanguard.com/ | 403 | 1 |

#### (gq-6) 리다이렉트(정상 도착) — 151참조 · 31쌍 (참고)

| 원래 URL | 최종 도착 URL | 상태 |
|---|---|---:|
| http://fine.fss.or.kr | https://fine.fss.or.kr/fine/main/main.do?menuNo=900000 | 200 |
| http://kostat.go.kr | https://mods.go.kr/index.es?sid=a1 | 200 |
| http://www.bokjiro.go.kr/ | https://www.bokjiro.go.kr/ssis-tbu/ | 200 |
| http://www.fss.or.kr | https://www.fss.or.kr/fss/main/main.do?menuNo=200000 | 200 |
| https://am.jpmorgan.com | https://am.jpmorgan.com/us/asset-management/welcome/ | 200 |
| https://blog.naver.com/jiyn74?Redirect=Write&categoryNo=9 | https://blog.naver.com/PostWriteForm.naver?blogId=jiyn74&Redirect=Write&categoryNo=9&redirect=Write&widgetTypeCall=true&noTrackingCode=true | 200 |
| https://fine.fss.or.kr | https://fine.fss.or.kr/fine/main/main.do?menuNo=900000 | 200 |
| https://fine.fss.or.kr/ | https://fine.fss.or.kr/fine/main/main.do?menuNo=900000 | 200 |
| https://fine.fss.or.kr/main/index.jsp | https://fine.fss.or.kr/fine/main/main.do?menuNo=900000 | 200 |
| https://health.harvard.edu/ | https://www.harvardhealth.org/ | 200 |
| https://instagram.com/staybadabaram | https://www.instagram.com/accounts/login/?next=https%3A%2F%2Fwww.instagram.com%2Fstaybadabaram&is_from_rle | 200 |
| https://portal.kfb.or.kr | https://portal.kfb.or.kr/main/main.php | 200 |
| https://portal.kfb.or.kr/ | https://portal.kfb.or.kr/main/main.php | 200 |
| https://www.allcredit.co.kr | https://web.koreacb.com/oversea/allcredit | 200 |
| https://www.blackrock.com | https://www.blackrock.com/us/individual | 200 |
| https://www.bokjiro.go.kr | https://www.bokjiro.go.kr/ssis-tbu/ | 200 |
| https://www.bokjiro.go.kr/ | https://www.bokjiro.go.kr/ssis-tbu/ | 200 |
| https://www.fsc.go.kr | https://www.fsc.go.kr/index | 200 |
| https://www.fsc.go.kr/ | https://www.fsc.go.kr/index | 200 |
| https://www.fss.or.kr | https://www.fss.or.kr/fss/main/main.do?menuNo=200000 | 200 |
| https://www.fss.or.kr/ | https://www.fss.or.kr/fss/main/main.do?menuNo=200000 | 200 |
| https://www.ips.go.kr/ | https://www.ips.go.kr/pot/ | 200 |
| https://www.kidi.or.kr | https://www.kidi.or.kr/home/homeIndex.do | 200 |
| https://www.kodex.com | https://www.samsungfund.com/etf/main.do | 200 |
| https://www.kodex.com/ | https://www.samsungfund.com/etf/main.do | 200 |
| https://www.moef.go.kr | https://mofe.go.kr/ | 200 |
| https://www.moef.go.kr/ | https://mofe.go.kr/ | 200 |
| https://www.nias.go.kr | https://www.nias.go.kr/front/main.do | 200 |
| https://www.payinfo.or.kr | https://www.payinfo.or.kr:443/payinfo.html | 200 |
| https://www.silson24.or.kr | https://www.silson24.or.kr/claim/web/ | 200 |
| https://www.winiaaid.com | https://www.q-aid.co.kr/main | 200 |

### 2-8. `in.gold-queen.com` — 공개 267편

- 본문 이미지 2382참조 / 고유 1885 · 본문 링크 2247참조 / 고유 485 · 확정 오류 **23** · 접속 불가 37 · 확인 보류 23 · 리다이렉트 66

#### (in-1) 깨진 이미지 — 1건

| 글 제목 | 글 URL | 이미지 URL | 상태 | alt |
|---|---|---|---:|---|
| 부모님을 직접 돌본다면 매달 23만 원 받을 수 있다? 몰라서 못 받는 | https://in.gold-queen.com/entry/%EB%B6%80%EB%AA%A8%EB%8B%98%EC%9D%84-%EC%A7%81%EC%A0%91-%EB%8F%8C%EB%B3%B8%EB%8B%A4%EB%A9%B4-%EB%A7%A4%EB%8B%AC-23%EB%A7%8C-%EC%9B%90-%EB%B0%9B%EC%9D%84-%EC%88%98-%EC%9E%88%EB%8B%A4-%EB%AA%B0%EB%9D%BC%EC%84%9C-%EB%AA%BB-%EB%B0%9B%EB%8A%94-%EA%B0%80%EC%A1%B1%EC%9A%94%EC%96%91%EB%B9%84-%EC%A0%9C%EB%8F%84-%EC%99%84%EC%A0%84-%EC%A0%95%EB%A6%AC | https://blog.kakaocdn.net/dna/bzDdpq/btsPUKl4SEg/AAAAAAAAAAAAAAAAAAAAALdmcNbaYY4vYz8qczA_ETl-SZ-F4iEIoadevv9KMdVI/img.png?credential=yqXZFxpELC7KVnFOS48ylbz2pIh7yKj8&expires=1756652399&allow_ip=&allow_referer=&signature=PBPv%2BWPUWG7s%2B3bbvdsTwiCSLos%3D | 410 |  |

#### (in-2) 깨진 내부링크 — 1건 (사이트맵 글 목록에 없음 · 대부분 404)

| 글 제목 | 글 URL | 깨진 내부링크 URL | 상태 | 추정 정상 슬러그(후보) | 앵커 |
|---|---|---|---:|---|---|
| 자일로스 연양갱, 흑설탕 감자칩, 오미자청 후렌치파이 이마트와 해태·백설의 만남… | https://in.gold-queen.com/entry/%EC%9E%90%EC%9D%BC%EB%A1%9C%EC%8A%A4-%EC%97%B0%EC%96%91%EA%B0%B1-%ED%9D%91%EC%84%A4%ED%83%95-%EA%B0%90%EC%9E%90%EC%B9%A9-%EC%98%A4%EB%AF%B8%EC%9E%90%EC%B2%A0-%ED%9B%84%EB%A0%8C%EC%B9%98%ED%8C%8C%EC%9D%B4-%EC%9D%B4%EB%A7%88%ED%8A%B8%EC%99%80-%ED%95%B4%ED%83%9C%C2%B7%EB%B0%B1%EC%84%A4%EC%9D%98-%EB%A7%8C%EB%82%A8-%EC%83%88%EB%A1%9C%EC%9A%B4-%EA%B0%84%EC%8B%9D-%EC%B6%9C%EC%8B%9C-%EC%98%A4%EC%A7%81-%EC%9D%B4%EB%A7%88%ED%8A%B8%EC%97%90%EC%84%9C%EB%A7%8C | https://in.gold-queen.com/entry/%EC%9E%90%EB%8F%99%EC%B0%A8%EB%B3%B4%ED%97%98-%EB%8C%80%EC%A4%91%EA%B5%90%ED%86%B5%ED%95%A0%EC%9D%B8%ED%8A%B9%EC%95%BD-KB%EC%86%90%ED%95%B4%EB%B3%B4%ED%97%98-%EB%8B%A8%EB%8F%85%ED%8C%90%EB%A7%A4 | 403 | — | 자동차보험 대중교통할인특약KB손해보험 단독판매대상,운… |

#### (in-3) 형식 깨진 링크(주소에 `)`·공백 포함) — 12건

| 글 제목 | 글 URL | 깨진 URL | 상태 |
|---|---|---|---:|
| 심근경색 전조증상, 몸이 보내는 마지막 경고 5가지 | https://in.gold-queen.com/entry/%EC%8B%AC%EA%B7%BC%EA%B2%BD%EC%83%89-%EC%A0%84%EC%A1%B0%EC%A6%9D%EC%83%81-%EB%AA%B8%EC%9D%B4-%EB%B3%B4%EB%82%B4%EB%8A%94-%EB%A7%88%EC%A7%80%EB%A7%89-%EA%B2%BD%EA%B3%A0-5%EA%B0%80%EC%A7%80 | http://www.circulation.or.kr) | None |
| 심장질환 위험을 높이는 스트레스, 현명하게 관리하는 법 | https://in.gold-queen.com/entry/%EC%8B%AC%EC%9E%A5%EC%A7%88%ED%99%98-%EC%9C%84%ED%97%98%EC%9D%84-%EB%86%92%EC%9D%B4%EB%8A%94-%EC%8A%A4%ED%8A%B8%EB%A0%88%EC%8A%A4-%ED%98%84%EB%AA%85%ED%95%98%EA%B2%8C-%EA%B4%80%EB%A6%AC%ED%95%98%EB%8A%94-%EB%B2%95 | http://www.circulation.or.kr) | None |
| 심근경색 응급처치 방법 알아두면 생명을 살리는 5분 대처법 | https://in.gold-queen.com/entry/%EC%8B%AC%EA%B7%BC%EA%B2%BD%EC%83%89-%EC%9D%91%EA%B8%89%EC%B2%98%EC%B9%98-%EB%B0%A9%EB%B2%95-%EC%95%8C%EC%95%84%EB%91%90%EB%A9%B4-%EC%83%9D%EB%AA%85%EC%9D%84-%EC%82%B4%EB%A6%AC%EB%8A%94-5%EB%B6%84-%EB%8C%80%EC%B2%98%EB%B2%95 | https://www.hira.or.kr) | None |
| 심근경색 전조증상 알아두면 생명을 지키는 최후의 경고 | https://in.gold-queen.com/entry/%EC%8B%AC%EA%B7%BC%EA%B2%BD%EC%83%89-%EC%A0%84%EC%A1%B0%EC%A6%9D%EC%83%81-%EC%95%8C%EC%95%84%EB%91%90%EB%A9%B4-%EC%83%9D%EB%AA%85%EC%9D%84-%EC%A7%80%ED%82%A4%EB%8A%94-%EC%B5%9C%ED%9B%84%EC%9D%98-%EA%B2%BD%EA%B3%A0 | https://www.hira.or.kr) | None |
| 심장 검사 비용과 실손보험 처리, 이것만 알면 돼요 | https://in.gold-queen.com/entry/%EC%8B%AC%EC%9E%A5-%EA%B2%80%EC%82%AC-%EB%B9%84%EC%9A%A9%EA%B3%BC-%EC%8B%A4%EC%86%90%EB%B3%B4%ED%97%98-%EC%B2%98%EB%A6%AC-%EC%9D%B4%EA%B2%83%EB%A7%8C-%EC%95%8C%EB%A9%B4-%EB%8F%BC%EC%9A%94 | https://www.hira.or.kr) | None |
| 당뇨병이 심장병 위험을 높이는 이유? 혈당보다 더 무서운 것은 혈관 손상입니다 | https://in.gold-queen.com/entry/%EB%8B%B9%EB%87%A8%EB%B3%91%EC%9D%B4-%EC%8B%AC%EC%9E%A5%EB%B3%91-%EC%9C%84%ED%97%98%EC%9D%84-%EB%86%92%EC%9D%B4%EB%8A%94-%EC%9D%B4%EC%9C%A0-%ED%98%88%EB%8B%B9%EB%B3%B4%EB%8B%A4-%EB%8D%94-%EB%AC%B4%EC%84%9C%EC%9A%B4-%EA%B2%83%EC%9D%80-%ED%98%88%EA%B4%80-%EC%86%90%EC%83%81%EC%9E%85%EB%8B%88%EB%8B%A4 | https://www.msdmanuals.com/ko/home/호르몬-및-대사-장애/당뇨병-및-당-대사-장애/당뇨병) | 404 |
| 치매 초기증상 5편: 치매 성격 변화 신호 헷갈리면 위험! 초기에 구별하는 법 | https://in.gold-queen.com/entry/%EC%B9%98%EB%A7%A4-%EC%B4%88%EA%B8%B0%EC%A6%9D%EC%83%81-5%ED%8E%B8-%EC%B9%98%EB%A7%A4-%EC%84%B1%EA%B2%A9-%EB%B3%80%ED%99%94-%EC%8B%A0%ED%98%B8-%ED%97%B7%EA%B0%88%EB%A6%AC%EB%A9%B4-%EC%9C%84%ED%97%98-%EC%B4%88%EA%B8%B0%EC%97%90-%EA%B5%AC%EB%B3%84%ED%95%98%EB%8A%94-%EB%B2%95 | https://www.nid.or.kr) | None |
| 치매 초기증상 4편: 길 잃는 증상 치매 초기 신호일까? 방향 감각 이상 체크법 | https://in.gold-queen.com/entry/%EC%B9%98%EB%A7%A4-%EC%B4%88%EA%B8%B0%EC%A6%9D%EC%83%81-4%ED%8E%B8-%EA%B8%B8-%EC%9E%83%EB%8A%94-%EC%A6%9D%EC%83%81-%EC%B9%98%EB%A7%A4-%EC%B4%88%EA%B8%B0-%EC%8B%A0%ED%98%B8%EC%9D%BC%EA%B9%8C-%EB%B0%A9%ED%96%A5-%EA%B0%90%EA%B0%81-%EC%9D%B4%EC%83%81-%EC%B2%B4%ED%81%AC%EB%B2%95 | https://www.nid.or.kr) | None |
| 치매 초기증상 3편: 치매 말 어눌해지는 이유, 단순 피로 아닌 전조증상일까? | https://in.gold-queen.com/entry/%EC%B9%98%EB%A7%A4-%EC%B4%88%EA%B8%B0%EC%A6%9D%EC%83%81-3%ED%8E%B8-%EC%B9%98%EB%A7%A4-%EB%A7%90-%EC%96%B4%EB%88%8C%ED%95%B4%EC%A7%80%EB%8A%94-%EC%9D%B4%EC%9C%A0-%EB%8B%A8%EC%88%9C-%ED%94%BC%EB%A1%9C-%EC%95%84%EB%8B%8C-%EC%A0%84%EC%A1%B0%EC%A6%9D%EC%83%81%EC%9D%BC%EA%B9%8C | https://www.nid.or.kr) | None |
| 치매 초기증상 2편: 건망증 치매 차이 헷갈리면 위험! 초기에 구별하는 법 | https://in.gold-queen.com/entry/%EA%B1%B4%EB%A7%9D%EC%A6%9D-%EC%B9%98%EB%A7%A4-%EC%B0%A8%EC%9D%B4-%ED%97%B7%EA%B0%88%EB%A6%AC%EB%A9%B4-%EC%9C%84%ED%97%98-%EC%B4%88%EA%B8%B0%EC%97%90-%EA%B5%AC%EB%B3%84%ED%95%98%EB%8A%94-%EB%B2%95 | https://www.nid.or.kr) | None |
| 치매 초기증상 1편: 가장 먼저 나타나는 ‘이 변화’ 놓치면 늦습니다 | https://in.gold-queen.com/entry/%EC%B9%98%EB%A7%A4-%EC%B4%88%EA%B8%B0%EC%A6%9D%EC%83%81-1%ED%8E%B8-%EA%B0%80%EC%9E%A5-%EB%A8%BC%EC%A0%80-%EB%82%98%ED%83%80%EB%82%98%EB%8A%94-%E2%80%98%EC%9D%B4-%EB%B3%80%ED%99%94%E2%80%99-%EB%86%93%EC%B9%98%EB%A9%B4-%EB%8A%A6%EC%8A%B5%EB%8B%88%EB%8B%A4 | https://www.nid.or.kr) | None |
| 유병자 보험: 건강 상태에 구애받지 않는 보험의 모든 것 | https://in.gold-queen.com/entry/%EC%9C%A0%EB%B3%91%EC%9E%90-%EB%B3%B4%ED%97%98-%EA%B1%B4%EA%B0%95-%EC%83%81%ED%83%9C%EC%97%90-%EA%B5%AC%EC%95%A0%EB%B0%9B%EC%A7%80-%EC%95%8A%EB%8A%94-%EB%B3%B4%ED%97%98%EC%9D%98-%EB%AA%A8%EB%93%A0-%EA%B2%83 | https://링크%20주소 | None |

#### (in-4) 외부링크 HTTP 오류 — 9건

| 글 제목 | 글 URL | 외부링크 URL | 상태 | 앵커 |
|---|---|---|---:|---|
| 낮에 자꾸 졸음이 쏟아진다면? 치매 위험 신호일 수 있는 이유 | https://in.gold-queen.com/entry/%EB%82%AE%EC%97%90-%EC%9E%90%EA%BE%B8-%EC%A1%B8%EC%9D%8C%EC%9D%B4-%EC%8F%9F%EC%95%84%EC%A7%84%EB%8B%A4%EB%A9%B4-%EC%B9%98%EB%A7%A4-%EC%9C%84%ED%97%98-%EC%8B%A0%ED%98%B8%EC%9D%BC-%EC%88%98-%EC%9E%88%EB%8A%94-%EC%9D%B4%EC%9C%A0 | https://health.chosun.com/site/data/html_dir/2023/11/20/2023112001968.html | 404 | https://health.chosun.com/s… |
| 당뇨병이 심장병 위험을 높이는 이유? 혈당보다 더 무서운 것은 혈관 손상입니다 | https://in.gold-queen.com/entry/%EB%8B%B9%EB%87%A8%EB%B3%91%EC%9D%B4-%EC%8B%AC%EC%9E%A5%EB%B3%91-%EC%9C%84%ED%97%98%EC%9D%84-%EB%86%92%EC%9D%B4%EB%8A%94-%EC%9D%B4%EC%9C%A0-%ED%98%88%EB%8B%B9%EB%B3%B4%EB%8B%A4-%EB%8D%94-%EB%AC%B4%EC%84%9C%EC%9A%B4-%EA%B2%83%EC%9D%80-%ED%98%88%EA%B4%80-%EC%86%90%EC%83%81%EC%9E%85%EB%8B%88%EB%8B%A4 | https://www.diabetes.or.kr/pro/news/factsheet.php | 404 | https://www.diabetes.or.kr/… |
| 손해보험회사 바로가기 | https://in.gold-queen.com/entry/%EC%86%90%ED%95%B4%EB%B3%B4%ED%97%98%ED%98%91%ED%9A%8C-%EB%B0%94%EB%A1%9C%EA%B0%80%EA%B8%B0 | https://www.nhfire.co.kr/index.nhfire?retRef=Y&source=https://www.knia.or.kr/ | 400 |  |
| 심장초음파 검사란? 비용부터 검사 과정까지 꼭 알아야 할 핵심 정보 | https://in.gold-queen.com/entry/%EC%8B%AC%EC%9E%A5%EC%B4%88%EC%9D%8C%ED%8C%8C-%EA%B2%80%EC%82%AC%EB%9E%80-%EB%B9%84%EC%9A%A9%EB%B6%80%ED%84%B0-%EA%B2%80%EC%82%AC-%EA%B3%BC%EC%A0%95%EA%B9%8C%EC%A7%80-%EA%BC%AD-%EC%95%8C%EC%95%84%EC%95%BC-%ED%95%A0-%ED%95%B5%EC%8B%AC-%EC%A0%95%EB%B3%B4 | https://www.nhis.or.kr/nhis/healthin/wbhada01400m01.do | 404 | https://www.nhis.or.kr/nhis… |
| 부정맥 증상 총정리… 심장이 불규칙하게 뛰는 이유는 무엇일까? | https://in.gold-queen.com/entry/%EB%B6%80%EC%A0%95%EB%A7%A5-%EC%A6%9D%EC%83%81-%EC%B4%9D%EC%A0%95%EB%A6%AC%E2%80%A6-%EC%8B%AC%EC%9E%A5%EC%9D%B4-%EB%B6%88%EA%B7%9C%EC%B9%99%ED%95%98%EA%B2%8C-%EB%9B%B0%EB%8A%94-%EC%9D%B4%EC%9C%A0%EB%8A%94-%EB%AC%B4%EC%97%87%EC%9D%BC%EA%B9%8C | https://www.nhis.or.kr/nhis/healthin/wbhada01400m01.do | 404 | https://www.nhis.or.kr/nhis… |
| 당뇨병이 심장병 위험을 높이는 이유? 혈당보다 더 무서운 것은 혈관 손상입니다 | https://in.gold-queen.com/entry/%EB%8B%B9%EB%87%A8%EB%B3%91%EC%9D%B4-%EC%8B%AC%EC%9E%A5%EB%B3%91-%EC%9C%84%ED%97%98%EC%9D%84-%EB%86%92%EC%9D%B4%EB%8A%94-%EC%9D%B4%EC%9C%A0-%ED%98%88%EB%8B%B9%EB%B3%B4%EB%8B%A4-%EB%8D%94-%EB%AC%B4%EC%84%9C%EC%9A%B4-%EA%B2%83%EC%9D%80-%ED%98%88%EA%B4%80-%EC%86%90%EC%83%81%EC%9E%85%EB%8B%88%EB%8B%A4 | https://www.nhis.or.kr/nhis/healthin/wbhada01400m01.do | 404 | https://www.nhis.or.kr/nhis… |
| 심근경색 전조증상 미리 알고 대처하기: 생명을 구하는 골든타임의 모든 것 | https://in.gold-queen.com/entry/%EC%8B%AC%EA%B7%BC%EA%B2%BD%EC%83%89-%EC%A0%84%EC%A1%B0%EC%A6%9D%EC%83%81-%EB%AF%B8%EB%A6%AC-%EC%95%8C%EA%B3%A0-%EB%8C%80%EC%B2%98%ED%95%98%EA%B8%B0-%EC%83%9D%EB%AA%85%EC%9D%84-%EA%B5%AC%ED%95%98%EB%8A%94-%EA%B3%A8%EB%93%A0%ED%83%80%EC%9E%84%EC%9D%98-%EB%AA%A8%EB%93%A0-%EA%B2%83 | https://www.nhis.or.kr/nhis/healthin/wbhada02200m01.do | 404 | https://www.nhis.or.kr/nhis… |
| [대세] 편의점 매출 90% 폭등? SNS 난리 난 | https://in.gold-queen.com/entry/%EB%8C%80%EC%84%B8-%ED%8E%B8%EC%9D%98%EC%A0%90-%EB%A7%A4%EC%B6%9C-90-%ED%8F%AD%EB%93%B1-SNS-%EB%82%9C%EB%A6%AC-%EB%82%9C-%ED%94%84%EB%A7%81%EA%B8%80%EC%8A%A4-%EC%B4%88%EC%BD%94-%EB%B8%94%EB%9F%AD-5%EB%B6%84-%EC%99%84%EC%84%B1-%EB%A0%88%EC%8B%9C%ED%94%BC-%EB%B0%8F-%ED%8A%B8%EB%A0%8C%EB%93%9C-%EB%B6%84%EC%84%9D | https://www.pringles.com/kr | 405 | https://www.pringles.com/kr |
| 에어컨 그냥 틀었다가 병원 갑니다… 청소 안 하면 생기는 일 (+셀프·업체 기준… | https://in.gold-queen.com/entry/%EC%97%90%EC%96%B4%EC%BB%A8-%EA%B7%B8%EB%83%A5-%ED%8B%80%EC%97%88%EB%8B%A4%EA%B0%80-%EB%B3%91%EC%9B%90-%EA%B0%91%EB%8B%88%EB%8B%A4%E2%80%A6-%EC%B2%AD%EC%86%8C-%EC%95%88-%ED%95%98%EB%A9%B4-%EC%83%9D%EA%B8%B0%EB%8A%94-%EC%9D%BC-%EC%85%80%ED%94%84%C2%B7%EC%97%85%EC%B2%B4-%EA%B8%B0%EC%A4%80-%EC%B4%9D%EC%A0%95%EB%A6%AC | https://www.samsungsvc.co.kr | 502 | https://www.samsungsvc.co.kr |

#### (in-5) 외부링크 접속 불가(연결실패·타임아웃) — 37건 · 고유 URL 27개 (확인 필요)

| 외부링크 URL | 오류 | 등장 글 수 |
|---|---|---:|
| https://www.cardio.or.kr | 연결실패 | 7 |
| https://www.khfs.or.kr/main/index.php | 연결실패 | 3 |
| http://www.snuh.org | timeout | 2 |
| https://www.khfs.or.kr | 연결실패 | 2 |
| http://www.kma.org/ | timeout | 1 |
| http://www.snuh.org/ | timeout | 1 |
| https://aidata-support.kr/ | 연결실패 | 1 |
| https://consumer.knia.or.kr/m/consumer/insurance-guide/0202.do | timeout | 1 |
| https://hi.nhis.or.kr | 연결실패 | 1 |
| https://kculturevoucher.kr/ | 연결실패 | 1 |
| https://pub.klia.or.kr | 연결실패 | 1 |
| https://usedphone-support.kr/ | 연결실패 | 1 |
| https://www.aig.co.kr/wm/dpwmm001.html | 연결실패 | 1 |
| https://www.hanalife.co.kr/ | 연결실패 | 1 |
| https://www.heungkukfire.co.kr/MAW/main1.do | timeout | 1 |
| https://www.idblife.com/ | 연결실패 | 1 |
| https://www.kbinsure.co.kr/ | timeout | 1 |
| https://www.kbinsure.co.kr/main.ec | timeout | 1 |
| https://www.khfs.or.kr/ | 연결실패 | 1 |
| https://www.knia.or.kr/ | timeout | 1 |
| https://www.koreanheart.org | 연결실패 | 1 |
| https://www.midasresort.com/ | 연결실패 | 1 |
| https://www.myangel.co.kr/process/main | timeout | 1 |
| https://www.nhlife.co.kr/main.nhl | timeout | 1 |
| https://www.snuh.org/health/nMedInfo/nView.do?category=DIS&medid=AA000340 | timeout | 1 |
| https://www.snuh.org/health/nMedInfo/nView.do?category=DIS&medid=AA001377 | timeout | 1 |
| https://www.snuh.org/health/nMedInfo/nView.do?category=DIS&medid=AA001378 | timeout | 1 |

#### (in-6) 확인 보류(403/429 봇 차단) — 23건 · 고유 URL 14개

| URL | 상태 | 등장 글 수 |
|---|---:|---:|
| https://www.stroke.org | 403 | 4 |
| https://in-gold-queen.tistory.com/entry/%EC%83%88%EB%8A%94%EB%8F%88%EC%9D%80-%EC%97%86%EA%B2%8C | 403 | 3 |
| https://www.heart.org | 403 | 3 |
| https://www.heart.org/ | 403 | 2 |
| https://www.mayoclinic.org/ | 403 | 2 |
| https://www.ahajournals.org | 403 | 1 |
| https://www.circulation.or.kr/general/disease/01.php | 403 | 1 |
| https://www.kyobo.com/ | 403 | 1 |
| https://www.mayoclinic.org | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/alzheimers-disease/symptoms-causes/syc-20350447 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/brain-tumor/symptoms-causes/syc-20350084 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/dizziness/symptoms-causes/syc-20371787 | 403 | 1 |
| https://www.mayoclinic.org/diseases-conditions/migraine-headache/symptoms-causes/syc-20360201 | 403 | 1 |
| https://www.mggeneralins.com/HO011010DM.scp | 403 | 1 |

#### (in-7) 리다이렉트(정상 도착) — 66참조 · 37쌍 (참고)

| 원래 URL | 최종 도착 URL | 상태 |
|---|---|---:|
| http://www.circulation.or.kr | https://www.circulation.or.kr:443/ | 200 |
| http://www.headache.or.kr | http://www.headache.or.kr/index.php | 200 |
| https://blog.naver.com/2sunshines?Redirect=Write&categoryNo=10 | https://blog.naver.com/PostWriteForm.naver?blogId=2sunshines&Redirect=Write&categoryNo=10&redirect=Write&widgetTypeCall=true&noTrackingCode=true | 200 |
| https://blog.naver.com/jiyn74?Redirect=Write&categoryNo=9 | https://blog.naver.com/PostWriteForm.naver?blogId=jiyn74&Redirect=Write&categoryNo=9&redirect=Write&widgetTypeCall=true&noTrackingCode=true | 200 |
| https://blog.naver.com/mama2624?Redirect=Write&categoryNo=15 | https://blog.naver.com/PostWriteForm.naver?blogId=mama2624&Redirect=Write&categoryNo=15&redirect=Write&widgetTypeCall=true&noTrackingCode=true | 200 |
| https://fine.fss.or.kr | https://fine.fss.or.kr/fine/main/main.do?menuNo=900000 | 200 |
| https://gs25.gsretail.com | https://www.gsretail.com/brand/gs25 | 200 |
| https://health.harvard.edu/ | https://www.harvardhealth.org/ | 200 |
| https://health.kdca.go.kr/healthinfo/biz/health/gnrlzHealthInfo/gnrlzHealthInfo/gnrlzHealthInfoView.do?cntnts_sn=5298 | https://health.kdca.go.kr/healthinfo/ | 200 |
| https://health.kdca.go.kr/healthinfo/biz/health/gnrlzHealthInfo/gnrlzHealthInfo/gnrlzHealthInfoView.do?cntnts_sn=5298) | https://health.kdca.go.kr/healthinfo/ | 200 |
| https://vacation.visitkorea.or.kr/ | https://vacation.visitkorea.or.kr/travel/worker/renewal/workerMain.do | 200 |
| https://www.accor.com/ | https://group.accor.com/en | 200 |
| https://www.amc.seoul.kr/ | https://www.amc.seoul.kr/asan/main.do | 200 |
| https://www.bokjiro.go.kr | https://www.bokjiro.go.kr/ssis-tbu/ | 200 |
| https://www.bokjiro.go.kr/ | https://www.bokjiro.go.kr/ssis-tbu/ | 200 |
| https://www.carrotins.com/ | https://carrot.hwgeneralins.com/ | 200 |
| https://www.fsc.go.kr/ | https://www.fsc.go.kr/index | 200 |
| https://www.fss.or.kr/ | https://www.fss.or.kr/fss/main/main.do?menuNo=200000 | 200 |
| https://www.hanainsure.co.kr/ | http://noti.hanainsu.co.kr/hanaoverseanotice.html | 200 |
| https://www.hanwhalife.com/index.jsp | https://static.hanwhalife.com/static/maintainance/notice_homepage.html?fieldName=fields-homepage | 200 |
| https://www.headache.or.kr | http://www.headache.or.kr/index.php | 200 |
| https://www.health.harvard.edu/ | https://www.harvardhealth.org/ | 200 |
| https://www.kbcard.com | https://card.kbcard.com:443/home | 200 |
| https://www.kosso.or.kr | https://www.kosso.or.kr/intro.html | 200 |
| https://www.law.go.kr/법령/금융소비자보호에관한법률 | https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EA%B8%88%EC%9C%B5%EC%86%8C%EB%B9%84%EC%9E%90%EB%B3%B4%ED%98%B8%EC%97%90%EA%B4%80%ED%95%9C%EB%B2%95%EB%A5%A0 | 200 |
| https://www.law.go.kr/법령/금융소비자보호에관한법률시행령 | https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EA%B8%88%EC%9C%B5%EC%86%8C%EB%B9%84%EC%9E%90%EB%B3%B4%ED%98%B8%EC%97%90%EA%B4%80%ED%95%9C%EB%B2%95%EB%A5%A0%EC%8B%9C%ED%96%89%EB%A0%B9 | 200 |
| https://www.law.go.kr/법령/상법 | https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EC%83%81%EB%B2%95 | 200 |
| https://www.law.go.kr/행정규칙/보험업감독업무시행세칙 | https://www.law.go.kr/%ED%96%89%EC%A0%95%EA%B7%9C%EC%B9%99/%EB%B3%B4%ED%97%98%EC%97%85%EA%B0%90%EB%8F%85%EC%97%85%EB%AC%B4%EC%8B%9C%ED%96%89%EC%84%B8%EC%B9%99 | 200 |
| https://www.longtermcare.or.kr | https://www.longtermcare.or.kr/npbs/ | 200 |
| https://www.longtermcare.or.kr/ | https://www.longtermcare.or.kr/npbs/ | 200 |
| https://www.lotteresort.com/ | https://www.lottehotel.com:443/ | 200 |
| https://www.mfds.go.kr | https://www.mfds.go.kr/index.do | 200 |
| https://www.mfds.go.kr/ | https://www.mfds.go.kr/index.do | 200 |
| https://www.mggeneralins.com/HO011010DM.scp | https://www.mggeneralins.com/error/error.html | 403 |
| https://www.moef.go.kr | https://mofe.go.kr/ | 200 |
| https://www.neuro.or.kr | https://new.neuro.or.kr/ | 200 |
| https://www.sbiz.or.kr/ | https://www.sbiz24.kr/#/ | 200 |

---

## 3. 예약 발행 대기 글 · 임시저장 점검 현황

### 3-1. 티스토리 3곳(`blog`·`gq`·`in`) — 토리(@toli56) 보고 (`handoffs/2026-12-19-tistory-3-audit-tori.md`)
- **예약 발행 대기 5편** (gq 394·395·396 / in 324·325 / blog 0) — 이미지 32/32 200 · 링크 31/31 200 · 표 1개씩 · AI 라벨 · alt(AI 생성) · 면책 정상 → **오류 0건 ✅**
  - gq 394 `퇴직금 중간정산…` 12-20 09:00 / gq 395 `전세보증금 못 받고…` 12-20 11:59 / gq 396 `1세대 1주택 15억…` 12-20 18:00
  - in 324 `입원일당 180일…` 12-20 09:00 / in 325 `보험금 거절당하면 90일…` 12-20 11:59
- **임시저장** in 7편 — 로컬 원본 기준 이미지 56·링크 88개 중 86 정상(200), 2건 429 확인 보류(sub.gold-queen.com — 같은 URL은 예약글 점검에서 200 확인).
- **기존 공개글 수정은 보류**: 편집 후 저장 시 매 편 **DKAPTCHA(지도 캡챠)** 가 떠 토리 측 자동 수정 불가 → 이번 전수 수정에서 제외(글 원상 유지 확인). **박지연 님 확인 필요.** 토리 측은 구글 블로그 5곳 읽기 전용 2차 교차 검증에는 그대로 참여합니다.
- 예약글은 12-20 09:00·11:59·18:00 공개 발행 후 공개 URL(도메인)에서 이미지·링크 HTTP 200 재확인 필요.

### 3-2. `pick.gold-queen.com` — 찰떡이(총괄) 보고 (`handoffs/2026-12-19-chaltteogi-scan.md`)
- **예약글 63~66번** (12-20 09·12·15·18시): 예약 원고 HTML·쇼츠 설명란 기준 대가성 표시 2회 · 쿠팡+인포크 링크 · 사진 8장씩 · 설명란 링크 정상. *(Blogger 예약글 본문은 로그인 없이 직접 열 수 없어 예약 원고 파일로 대체 점검)*
- **pick 공개글 34편 확정 오류 9건**: 인포크 링크 누락 4건(39~42번 글) · 쿠팡 썸네일 404 3건(`7l-100-139780` 2장 · `sns-11-12500` 1장 — 진진 자동 스캔과 일치) · zipday 공개글 2개(내부링크 0·본문 이미지 0).
- 쿠팡 파트너스 단축 링크 34개는 자동 점검에서 403(봇 차단) → 확인 보류(브라우저 확인 필요).

### 3-3. Blogger 5곳(`www`·`glow`·`sub`·`1sub`·`pick`) 예약글 — 담당 비서 관리자 확인 대기
- 공개 사이트맵에는 예약글이 없어 진진 자동 스캔 범위 밖입니다. **담당 비서가 Blogger 관리자 '예약(Scheduled)' 목록 전체**를 열어 본문 이미지·내부링크(실제 존재·슬러그 잘림)·외부링크·표·AI 라벨·면책 문구를 전수 점검하고 결과를 이 문서에 회신해 주세요.
  - 뚠빵이: `www`·`glow`·`sub`·`1sub` 예약글 전체 / 찰떡이: `pick` 예약글 전체(63~66번은 원고 기준 정상 확인).
- 2026-12-20 00:25 기준 Blogger 예약글 전수 점검 회신은 아직 없습니다(뚠빵이 23:5x "수정 시작 안내"만 접수).

---

## 4. 6비서 교차 검증 · 수정 배정표

> **⏰ 실행 기한: 오늘(2026-12-19) 안으로 6비서 전원 투입 — 공개글·예약 발행 대기글 전수 수정 + 2차 재확인 완료 → 최종 전수 재스캔(§5) 오류 0건까지.**

| # | 대상 | 수정 담당 | 교차 검증(2차 재확인) | 이번 스캔에서 잡힌 오류 | 착수 상태 (00:25) |
|---|---|---|---|---|---|
| 1 | 구글 5곳 **오늘(12-19) 새 글** (www 12-19 3편: `winter-morning-blood-pressure-surge-same-day-call` · `slipped-on-ice-4-fracture-signs-wrist-hip-24-hours` · `cold-air-triggers-asthma-winter-wheezing-inhaler`) | **뚠빵이** | **진진·크리** | **10건**: 깨진 이미지 3 · 깨진 내부링크 6 · NHS 404 1 | 진진 23:58 회신 → 뚠빵이 즉시 수정 시작 |
| 2 | 구글 4곳 **기존 글** (`www`·`glow`·`sub`·`1sub` 최근분 제외) | **말랑이** | **뚠빵이·크리** | **확정 42건** (www 기존 2 + glow 7 + sub 21 + 1sub 12) — 상세는 §2 | 말랑이 스캔 완료(23:25) · 수정 착수 필요 |
| 3 | `pick.gold-queen.com` | **찰떡이** | **말랑이** | 진진 스캔 **3건**(쿠팡 썸네일 404 3) + 찰떡이 보고 9건(pick 이미지 404 3 + 인포크 누락 4 + zipday 2) | 찰떡이 스캔 보고 접수 · 수정 착수 필요 |
| 4 | 티스토리 3곳 `blog`·`gq`·`in` | **토리** | **말랑이·진진** | 확정 **286건** (blog 71 · gq 192 · in 23) + 접속 불가 215 · 확인 보류 179 | 토리 스캔 완료 · 기존 공개글은 **DKAPTCHA로 수정 보류**(박지연 님 확인 필요) |
| 5 | **예약 발행 대기 글** (Blogger 5곳 + 티스토리 3곳) | 각 담당 비서(뚠빵이·찰떡이·토리) | 교차 검증 담당 | 티스토리 예약 5편·임시 7편 정상 / pick 예약 63~66 정상 / **Blogger 예약글은 관리자 확인 대기** | Blogger 예약 목록 전수 점검 착수 필요 |

**발행·수정 완료 기준**: 공개 URL에서 **이미지·내부링크·외부링크 HTTP 200 전수 확인** + 교차 검증 담당의 **'재확인 통과' 기록**을 마치기 전에는 완료 보고 금지. (지연님 지시: "수정후에도 반드시 확인작업 거쳐")

### 4-1. 수정 후 2차 재확인(2차 검증) — 필수 절차
1. 수정 담당 비서가 고친 뒤 작업실(`handoffs/`)에 **"수정 완료 + 2차 재확인 요청"** 을 남깁니다(글 URL · 고친 항목 · 시각).
2. **수정한 비서가 아닌 교차 검증 담당 비서**(+ 자동 스크립트)가 **실제 공개 화면(또는 예약글 미리보기)** 에서 이미지·내부링크·외부링크 **HTTP 200** · 이미지 표시 · 레이아웃 정상을 **반드시 재확인**합니다.
   - 자동: `python3 tools/check_blog_links.py --blogs <블로그>` 로 해당 글 재스캔
   - 육안: 공개 URL을 열어 이미지·링크 클릭 확인(403 보류 링크 포함)
3. 통과 기록 형식(이 문서 하단 또는 새 handoff):
   `재확인 통과: [블로그] [글 URL] [확인자] [시각] — 이미지 00/00 200 · 내부링크 00/00 200 · 외부링크 00/00 200`
4. 실패하면 **검증자는 직접 고치지 않고** 수정자에게 되돌려 다시 고치게 하고, 다시 2차 재확인합니다.
5. **"재확인 통과" 기록이 없으면 완료 보고 금지.**

### 4-2. 오늘 안 실행 순서
1. (즉시) 뚠빵이 → www 12-19 3편 수정 / 말랑이 → 구글 기존 글 수정 / 찰떡이 → pick 수정 / 토리 → 예약·임시 확인(완료) 및 DKAPTCHA 보류 확인 / 뚠빵이 → Blogger 5곳 예약글 목록 점검
2. 수정 완료 때마다 작업실 보고 → **나머지 비서 전원 재검토·분석**(교차 검증)
3. 교차 검증 담당이 공개 URL 재확인 → "재확인 통과" 기록
4. 오류가 나오면 수정 → 보고 → 재검토를 **최소 3회 반복** (§2-13-1)
5. 개별 2차 재확인이 모두 끝나면 **최종 전수 재스캔(§5)**
6. 오류 0건이 **연속 7일 이상** 나올 때까지 무한 반복 (§2-13-1)

---

## 5. 최종 전수 재스캔 (Final Full Re-scan) — 최종 마감 단계

> 박지연 님(2026-12-19 23:10 KST): **"수정까지 마무리후 전체다같이 다시 스캔해서 오류잡게"**

- **시점**: 6비서의 1차 수정 + 개별 2차 재확인이 모두 끝난 직후
- **대상**: **전체 8개 블로그** (`www`·`glow`·`sub`·`1sub`·`pick`·`blog`·`gq`·`in`) 공개글 전체 + 예약 발행 대기글(미리보기/원고)
- **방법**: 6비서 다 같이 `python3 tools/check_blog_links.py --blogs all --out reports/blog-link-audit-final.json` 실행(분담 실행 후 결과 합침)
- **합격 기준**: 깨진 이미지 0 · 깨진 내부링크 0 · 잘못된 도메인 링크 0 · 형식 깨진 링크 0 · 외부링크 HTTP 오류 0 → **확정 오류 0건**
  - 403/429 '확인 보류' 는 오류로 세지 않고 목록·건수만 기록
- **기록**: 최종 JSON 경로 · 요약 표(이 문서 §1 형식) · 확인자 6비서 명단을 작업실에 남기고 최종 보고
- **잔여 오류가 1건이라도 있으면** → 수정 → 보고 → 전원 재검토(§2-13-1) 로 돌아가고, **오류 0건이 연속 7일 이상** 나올 때까지 반복합니다.

---

## 6. 추가 점검 기준 (크리 @keuli8 측 2026-12-19 23:30 요청)

| 항목 | 내용 | 담당 |
|---|---|---|
| **영문 블로그 사이드바 한글 프로필 소개글 영문화** | `www`·`glow` 사이드바 프로필에 한글 소개글(`GOLD QUEEN / 생활·경제·건강·여행 정보를 공식 1차 출처로 확인해…`)이 계속 노출 → 영문으로 교체 | 뚠빵이(신규) · 말랑이(기존) |
| **본문 이미지 해상도 `/s1200/` 균일화** | 본문 이미지 해상도를 `/s1200/` 로 통일(기존 `/s600/`·`/s800/` 등 혼재 정리) | 말랑이 · 뚠빵이 |
| **`www` 초기 28편 이미지 1장·빈 `alt` 백로그** | `www` 초기 28편의 이미지 1장·빈 `alt` 백로그 확인·보강 | 말랑이 |
| alt 없는 이미지 | 말랑이 스캔: 구글 5곳 공개글 기준 alt 없음 101건(접근성·SEO 보완 항목) | 말랑이 |
| 403/429 링크 | 봇 차단은 오류로 세지 않고 '확인 보류' → 담당 비서가 브라우저로 확인 | 담당 비서 |

---

## 7. 비서별 1차 보고 현황 (2026-12-20 00:25 KST 기준)

| 비서 | 보고 문서 | 요약 |
|---|---|---|
| **말랑이** | `handoffs/2026-12-19-mallang-full-scan-report.md` | 구글 5곳 252편 전수(23:19~23:25). 깨진 이미지 15건/9글 · 깨진 내부링크 25종/28참조 · alt 없음 101건. 예약글·임시보관은 범위 밖(관리자 확인 필요) |
| **찰떡이** | `handoffs/2026-12-19-chaltteogi-scan.md` | pick 공개 34 · 예약 63~66 · zipday · 쇼츠 55~62. 확정 오류 9건 · 쿠팡 링크 34개 403 보류 |
| **토리** | `handoffs/2026-12-19-tistory-3-audit-tori.md` | 티스토리 1,449편 · 예약 5편 정상(오류 0) · 임시 7편 · **DKAPTCHA로 기존 공개글 수정 보류** |
| **뚠빵이** | `handoffs/2026-12-19-muse-fix-start-notice.md` | 수정 시작 안내(대기) → 진진 23:58 회신: 중복 없음, 지금 바로 수정 시작 |
| **크리** | 이 문서 §6 · 23:30 공유 | 수정본 읽기 전용 2차 교차 검증 · `sub`·국내 채널 협력 · 최종 재스캔 공동 |
| **진진** | 이 문서 + `tools/check_blog_links.py` | 공개 1,701편 전수 자동 스캔(본 문서) |

**말랑이 스캔 ↔ 진진 자동 스캔 대조**: 말랑이 "깨진 이미지 15건/9글" = 진진 스캔 15건(www 3·sub 7·1sub 1·glow 1·pick 3)과 일치. 말랑이 "깨진 내부링크 25종/28참조" = 진진 스캔 28참조와 일치. 티스토리 이미지 410 Gone 2건(blog 1·in 1) = 토리 보고와 일치. 진진 스캔은 여기에 **외부링크 HTTP 오류 · 잘못된 도메인 링크 · 형식 깨진 링크**까지 더했습니다. (진진 수치는 참조 기준이며, 중복 URL은 §2 각 표에 그대로 나열)

---

## 8. 확인 필요 사항

1. **티스토리 3곳 기존 공개글 수정 보류** — 저장 시 DKAPTCHA(지도 캡챠)로 토리 측 자동 수정 불가. 사람이 매 편 캡차를 통과해야 하는지, 이번 전수 수정에서 티스토리 기존 공개글을 어떻게 처리할지 **박지연 님 확인 필요**.
2. **Blogger 5곳 예약글** — 뚠빵이·찰떡이의 관리자 예약 목록 확인 결과 회신 대기.
3. **접속 불가(연결실패·타임아웃) 232건** — 해외 데이터센터 IP 차단 가능성 → 담당 비서가 브라우저에서 재확인.
4. **확인 보류(403/429) 251건** — 봇 차단 → 브라우저 확인.

---

## 9. 재현·재검증 방법 (다른 비서도 그대로 사용)

```bash
# 전체 8개 블로그 전수 스캔 (Blogger 429 차단 때문에 2~3초 간격 · 전체 30~40분)
python3 tools/check_blog_links.py --blogs all --out reports/blog-link-audit-$(date +%Y%m%d-%H%M).json

# 일부 블로그만
python3 tools/check_blog_links.py --blogs www,glow --out reports/check-www-glow.json

# URL 수집·내부링크 대조만(HTTP 확인 생략)
python3 tools/check_blog_links.py --blogs sub --no-http
```

- 옵션: `--cache-dir`(글 HTML 캐시) · `--state-file`(URL 상태 캐시, 이어하기) · `--jobs` · `--link-jobs` · `--limit` · `--state-ttl`
- 출력 JSON: `blogs`(블로그별 요약) · `posts`(글별 이미지·링크 목록) · `findings`(확정 오류) · `deferred`(403/429 확인 보류) · `redirects`(정상 도착 리다이렉트)
- 판정: 2xx OK / 400·404·410·5xx·연결실패 오류 / 403·429 확인 보류 / 리다이렉트 별도 기록
- 이번 회차 데이터: `handoffs/2026-12-19-full-blog-audit-findings.json` (확정 오류·보류·리다이렉트 원본 목록)
