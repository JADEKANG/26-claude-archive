---
name: fpp-final-practices
description: "서강 FPP(C/C++·openFrameworks) 기말 대비 — Week08~13 실습 컴파일 점검 완료, 에러 3건 노션 정리, 제이드가 직접 수정 예정 (2026-12-09)"
metadata:
  node_type: memory
  type: project
  originSessionId: 6761404d-e84d-4353-ae97-f581a8f3da24
  modified: 2026-12-09T14:56:51.550Z
---

FPP 기말 공부용으로 실습을 직접 돌려보려고 `~/Desktop/Courses/sogang/FPP/Practices` 전체를 컴파일 점검함 (2026-12-09).

- 범위: Week 08~13만 (mid 폴더는 제외하라고 함). 10~13주차는 openFrameworks 프로젝트(각 폴더에서 `make Debug`), OF 위치 `FPP/of_v0.12.1_osx_release`.
- 에러 3건: `week_08/pr5.c`(빈 파일, 완성본은 mid/week_08/pr5.c) / `week_11/prac_06`(NUM 미정의 + 미완성 코드) / `week_13/prac_04`(Circle의 `update()` ↔ 호출은 `move()`).
- 결과 노션: https://app.notion.com/p/4319bc7d8fb6803da155c89f75040867 ("실습 컴파일 에러 정리 | Week 08–13")
- 강의자료 인덱스 노션: https://app.notion.com/p/cc480f93b538498b9ee7e50377f9ea38 (Week 08/09/10–11/12–13 notion.site 링크) — 읽는 법은 [[notion-site-public-fetch]]

**Why:** 제이드는 수업 때 놓친 부분 때문에 안 돌아가는 실습을 기말 전에 직접 고치며 공부하려 함.
**How to apply:** 코드 수정은 제이드가 직접 함 — 요청 없이 고치지 말 것. 다음엔 수정 후 재빌드 확인, 또는 개념 질문/기말 대비로 이어질 가능성. 관련: [[c-programming-study]]
