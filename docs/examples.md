# Examples · 활용 예시

[English overview](../README.md) · [한국어 소개](../README.ko.md) · [Setup · 설정](technical-guide.md)

These are suggested prompts. The [QuietWay walkthrough](../README.md) shows an actual Codex app run. Start each example in a separate chat. Use fictional or public information only.

아래 세 가지는 응용 예시입니다. [실제 Codex 앱 실증](../README.ko.md)과 구분해 각 예시를 새 대화에서 시험해 보세요.

## Research · 연구 설계

> $project-workrooms Compare two ways to test a vibration cue for pedestrians. Have A outline a controlled study and B outline a field study. Ask each for one risk and one way to reduce it. Do not invent findings.

> $project-workrooms 보행자용 진동 안내 기능의 검증 방법을 비교해 줘. A는 실험실 연구, B는 현장 연구를 설계하고 각자 위험 요인과 대응책을 하나씩 제시해 줘. 실험 결과는 지어내지 마.

## Software · 앱 개발

> $project-workrooms Plan offline note editing. Have A outline the screen flow, B list sync conflicts and C draft acceptance tests. Leave the code unchanged.

> $project-workrooms 오프라인 메모 편집 기능을 기획해 줘. A는 화면 흐름, B는 동기화 충돌 사례, C는 인수 테스트를 작성해 줘. 코드는 수정하지 마.

Follow up in the same chat with “Ask B to cover edits on two devices.” Check that A and C keep their original replies.

같은 대화에 “B에 두 기기에서 동시에 수정하는 경우도 추가해 달라고 해 줘”라고 요청하고 A와 C의 답변이 유지되는지 확인합니다.

## Writing · 문서 작성

> $project-workrooms Our fictional library will close on May 8 for repairs. Returns are extended to May 9. Have A draft a notice and B write three FAQ entries. Flag any missing details.

> $project-workrooms 가상의 도서관이 5월 8일 보수 공사로 휴관하고 반납 기한을 5월 9일까지 연장해. A는 공지문, B는 자주 묻는 질문 세 개를 작성해 줘. 빠진 정보는 표시해 줘.

## Earlier six-night test · 기존 6박 7일 검산 예시

This separate scenario supplies fixed prices and schedules the follow-up in advance. Expect KRW 2,800,000 per person, or KRW 2,960,000 with one extra hotel night. Registration is excluded.

README의 3박 4일 사례와 달리 금액과 후속 지시를 처음부터 지정합니다.

Codex에서는 아래 첫 단어를 `$project-workrooms`로 바꿉니다. 학회 발표를 준비하는 가상 사례입니다.

> /project-workrooms 이 대화를 [전략실] QuietWay 발표 준비로 삼고 새 실행실 네 개를 동시에 만들어 주세요. 지원하면 전략실 바로 아래에 A~D 순서로 고정하세요. 손목의 진동 위치로 네 방향을 알려 주는 가상 밴드입니다. 참가자 16명이 인접 방향을 혼동한다고 가정합니다. 실제 정확도와 안전성은 확인하지 않았습니다. 연구와 일정, 비용이 모두 가상임을 각 답변에 표시하세요.
>
> [실행실] A 발표 원고는 영어 슬라이드 6장 분량의 제목과 한 문장씩, B 영어 대본은 5분 분량의 6단락, C 예상 문답은 영어 4쌍, D 일정·경비는 한국어로 작성하세요. 4월 12일 입실, 13~17일 행사, 18일 퇴실입니다. 항공 140만 원, 숙박 1박 16만 원, 식비 하루 5만 원씩 7일, 교통 총 9만 원입니다. 등록비는 별도입니다. 숙박만 하루 더 늘릴 때의 금액도 계산하세요.
>
> 네 방의 최초 답변을 확인한 후 같은 C에만 기존 문답 네 쌍을 그대로 두고 검증 문답 두 쌍을 더하도록 지시하세요. 각 방에는 읽기 좋은 본문을 남기고 전략실에 방별 링크 또는 대화 ID와 최신 결과를 모아 주세요.

검산은 항공 140만 원 + 숙박 16만 원 × 6박 + 식비 5만 원 × 7일 + 교통 9만 원 = 280만 원입니다. 다른 조건은 그대로 두고 숙박만 1박 늘리면 296만 원입니다. 등록비는 별도입니다.
