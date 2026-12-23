[← Noah Kim](https://github.com/nkxwert)　 /　 **Featured Projects**　 /　 [Other Works →](./OTHER_WORKS.md)

# Featured Projects

[Mini-SIEM](#mini-siem) · [Excollabdraw](#excollabdraw) · [BLROME](#blrome) · [Activity Tracker](#activity-tracker) · [RGS 대나무숲](#rgs-대나무숲) · [영작 연습장](#영작-연습장) · [반복학습](#반복학습)

## Mini-SIEM

**팀 프로젝트 · 보안 모니터링**　 [서비스 열기 ↗](https://sentinel-delta-two.vercel.app)

팀에서 인증 백엔드와 보안 알림을 맡았습니다. 로그인한 사용자도 역할에 따라 접근할 수 있는 기능이 달라지도록 FastAPI에서 권한을 검사합니다. 보안 이벤트는 두 단계의 임계값으로 판별하고 담당자에게 Slack DM을 보냅니다.

`FastAPI` `JWT` `bcrypt` `RBAC` `Slack API`

## Excollabdraw

**실시간 협업 화이트보드**　 [화이트보드 열기 ↗](https://exclidraw-live-collab.vercel.app)

여러 사람이 같은 캔버스에서 그림을 그리고 수정할 수 있습니다. 펜을 움직일 때마다 데이터를 쓰면 요청이 너무 많아져서, 짧은 간격으로 들어오는 변경을 모아 동기화했습니다. 크기가 큰 이미지는 Cloudinary에 따로 저장합니다.

`React` `Excalidraw` `Firebase Realtime Database` `Cloudinary` `Vercel`

## BLROME

**모바일 브라우저**　 [저장소 ↗](https://github.com/nkxwert/Blrome)

사이트마다 하루 사용 시간을 정할 수 있는 브라우저입니다. 탭을 열어 두기만 한 시간을 사용량으로 잡지 않도록 화면에 표시되는 동안만 시간을 잽니다. 주소창 옆에서 남은 시간을 확인하고, 하루 기록을 10분 단위 시간표로 돌아볼 수 있습니다.

`Flutter` `Dart`

## Activity Tracker

**Windows 사용 시간 분석**　 [저장소 ↗](https://github.com/nkxwert/Activity-tracker) · [Windows 빌드 ↗](https://github.com/nkxwert/Activity-tracker/actions)

현재 활성화된 창을 감지해 프로그램별 사용 시간을 기록합니다. 결과를 도넛 차트로 살펴보고 클래식 보기와 카드 보기를 전환할 수 있습니다. Python이 없는 PC에서도 실행할 수 있게 GitHub Actions에서 실행 파일을 빌드합니다.

`Python` `CustomTkinter` `GitHub Actions`

## RGS 대나무숲

**익명 커뮤니티 · 운영 도구**

하나의 HTML 파일로 시작한 익명 커뮤니티입니다. 게시물 반응과 쪽지를 구현하고, 운영하면서 생긴 요청을 반영해 수개월에 걸쳐 가입 승인과 차단, 이의 신청을 처리하는 관리자 화면을 만들었습니다.

`JavaScript` `Firebase` `Cloudinary`

## 영작 연습장

**학교 시험 대비 웹 앱**　 [저장소 ↗](https://github.com/nkxwert/english-grammer)

수업 본문으로 영작 문제를 만들고 링크를 공유하면 학생들이 로그인 없이 풀 수 있습니다. 작성한 답에는 AI가 문장별 설명과 점수를 제공합니다. 학교 논술형 시험에 맞춰 조건부 요약, 본문 어휘 찾기, 조건 영작도 연습할 수 있습니다.

`JavaScript` `Firebase` `Vercel`

## 반복학습

**복습 일정 관리 PWA**　 [저장소 ↗](https://github.com/nkxwert/repeat-study)

오늘 복습할 내용을 한 화면에 모아 보여 줍니다. 어려웠던 내용은 더 빨리 다시 보고, 쉬웠던 내용은 다음 단계를 건너뛰도록 복습 간격을 조정합니다. 기록은 기기의 IndexedDB에 저장하고 JSON으로 백업할 수 있습니다.

`TypeScript` `IndexedDB` `PWA`

[맨 위로 ↑](#featured-projects)　 /　 [Other Works →](./OTHER_WORKS.md)
