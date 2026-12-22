---
name: project_xr_research
description: "제이드 XR 연구(학부 인턴, ISMAR 목표) — 세계 물리 규칙 × 애니메이션 과장 Plausibility. 박사님(xr-researcher)과 1주차 필터 파이프라인 진행 중, 진척은 작업폴더 PROGRESS.md"
metadata:
  node_type: memory
  type: project
  originSessionId: 4cfd35a1-a2c5-4f81-ad55-ba30eb562da9
  modified: 2026-11-17T08:00:00.000Z
---

2026-11-09 시작. 제이드의 **개인 연구 프로젝트** (EO 업무와 별개). 앞으로 계속 디벨롭할 예정. 주제는 확정(아래 캐치업 참조).

**전담 에이전트:** `~/.claude/agents/xr-researcher.md` — XR 분야 30년 연구 경력의 연구자, 애니메이터 출신. 세션 전체를 이 페르소나로 하려면 `claude --agent xr-researcher`.

**셋업 현황 (2026-11-09):**
- uv/uvx 설치됨 (`~/.local/bin`)
- Blender 5.2.3: MCP 애드온(ahujasid/blender-mcp, "MCP for Blender" v1.8) 설치·활성화 완료. Claude Code user 스코프에 `blender` MCP 서버 등록(`uvx blender-mcp`). 사용 시 Blender에서 N 사이드바 → MCP for Blender → Connect.
- Unity: 에디터 2022.3.21f1, 6000.6.8f1 설치돼 있음. 프로젝트 아직 없음. CoplayDev unity-mcp 사용 예정 — 프로젝트 생성 후 Package Manager git URL `https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#main` → Window > MCP for Unity > Configure All Detected Clients.

**Why:** 제이드는 XR/HCI 쪽 커리어를 지향 ([[user_career_background]]), DL&CV 수강과도 연결 ([[project_last_semester_course_choice]]).

**How to apply:** 재개 시 `~/Desktop/Personal Prj/Test/xr_filter_wk1/PROGRESS.md`(로드맵·현재 위치·결정 대기)부터 읽고 박사님 호출. 노션 원본은 읽기 전용.

**호칭 (2026-11-09):** 제이드는 xr-researcher 에이전트를 **"박사님"**이라고 부름. ("xr 매니저"도 같은 에이전트)
**연구 자료 (최신, 읽기 전용·수정 절대 금지):** 제이드 개인 워크스페이스 Meeting log DB https://app.notion.com/p/4139bc7d8fb680039edcd63913288c07 (상위 "2026 Q3Q4"). 최종본 = "IRB 제출용 최종 피드백 전 정리" 4139bc7d8fb6804d82f2ed63c1859ff4 (10/28) + 1103 정기미팅. 10/28 이후가 최신. (perfect-menu-9e0.notion.site 공개링크·구 워크스페이스 사본은 Notion 연결로 안 열림/구버전)
**HMD 확정:** HTC VIVE Focus Vision + 컨트롤러, 렌더링 PC 별도. **Unity = 6000 확정 (2026-11-09).** 박사님 작업 산출물 폴더: ~/Desktop/Personal Prj/Test/xr_filter_wk1/ (1주차 2번 JSON 추출 완료, 3번 상체 Wang 필터 대기).

**캐치업 결과 (2026-11-09, 박사님):**
- 위 공개 사이트 링크는 Notion MCP로 접근 불가(404). 대신 연결된 워크스페이스의 "2026 Q3Q4" 페이지(id 3d59bc7d8fb680818d8de86a9d700545) 하위 연구 페이지들을 읽음 — 같은 자료로 추정, 제이드 확인 필요. 최신 편집 10/13.
- 연구 = 학부 인턴 연구(지도교수 김하연, 서강대). 주제 3 확정: "세계의 물리 규칙에 따른 애니메이션식 움직임 과장의 Plausibility". 목표 ISMAR(2027.3 초 제출).
- 설계(1013 최종안): 환경(VR 재현 방/패스스루 실제 방) 2 × 물리 규칙(현실/만화=공·상자 squash&stretch) 2 × 과장 강도(원본/약/강) 3, 참가자 내, 48클립(사건4×원인4×테이크3), 캐릭터 2m 앞 관찰, 재생 중 원인 4지선다 + 시행 후 Plausibility 7점. 과장 = Cartoon Animation Filter(Wang 2006)로 anticipation/follow-through만, IK 발 보정 파이프라인이 기여 1. ~50명(IRB 상한 70).
- 미해결: HMD 모델, 입력 방식, 모캡 장비, 교수님 질문 리스트 답변, IRB 제출 여부(10월 말 예정이었음).
- 박사님 제안 다음 단계: Blender에서 공개 모캡에 Cartoon Animation Filter+IK 사전 검증 프로토타입 → FBX로 Unity(재생·규칙 시뮬·응답 UI·로그).

**최신본 캐치업 (2026-11-09 2차):** 위 "2026 Q3Q4"(10/13)는 구버전. 최신 = Meeting log DB (collection://4139bc7d-8fb6-801d-9f13-000b56022d74), 최종본 "IRB 제출용 최종 피드백 전 정리"(4139bc7d8fb6804d82f2ed63c1859ff4, 10/28). 1103 정기미팅 페이지는 본문 비어 있고 tiro 링크는 로그인 필요 → 내용 미확인.
- 변경: 모캡 폐기→Mixamo 동작 선별(16개, 하한 12, 60fps, In Place 끔), 원인 4지선다 폐기→H2=상자 이탈 순간 트리거 예측. 필터=상체(척추·머리·양팔) 로컬 회전만, root·다리 제외(발 IK 없음). 상자=양 손목 중점 고정 오프셋, 놓는 프레임에 해제+속도 전달. 강도=양손목+머리 월드 피크 변위 증가율, 이득 이분탐색, 강은 파일럿 2단계. 매 시행 Plausibility+과장 7점, 블록 끝 규칙·환경·IPQ G1. 본실험 60명(IRB 상한 70), 사례비 3.5만/시간.
- HMD = HTC VIVE Focus Vision + 컨트롤러, 렌더링 PC 별도(스트리밍 가능성). Unity 중심 파이프라인(4.2).
- IRB: 10/30 최종 피드백·"제출 최종 Archive" 존재 → 제출 추정, 명시 확인 필요. 1027안은 root 수직이동 포함, 1028 최종은 root 전체 제외(의도 확인).
- 박사님 제안 Blender 역할: (1) 필터·강도측정 골든 레퍼런스(Unity 구현 교차검증) (2) 물리 가능성 검사 지표(COM/지지면, 손-상자 관통, 이탈속도) 시각화 (3) VR 재현 방 1:1 모델링.

**1103 정기미팅 (페이지 4139bc7d8fb680679877e21b9799f98a + 하위 "구현 1주차 목표 (1)"):**
- 타임라인(IRB 승인 11/16 가정): 승인 전=Mixamo 선별·필터·환경 구현·자체 리허설 / 11/16~12/6 파일럿 1~3단계 / 12/7~12/20 수정·재파일럿 / 12/21~1/24 본실험(60, 최대 70) / 1/25~2/7 분석 / 2/8~3월 중순 논문, 3월 중순 투고 / ~2027-03-31 IRB 종료.
- 구현 1주차: Mixamo 상자 던지기/떨어뜨리기 동작 1개 FBX(In Place 끔) → **Blender Python**으로 전 프레임 전 본 로컬 쿼터니언 + 양손목·머리 월드 좌표 JSON 저장 → 상체 본만 회전벡터(첫 프레임 기준 log map, 3채널)로 바꿔 Wang 필터 → 쿼터니언 복원 → FBX로 Unity(Humanoid)에서 필터 有/無 두 아바타 나란히 재생·녹화. 확인 포인트: gain 올리면 준비·마무리 동작이 눈에 띄게 커지는가.
- 옵션: Mixamo 후보 선별 표, 아바타 구매(남/여 사람), 이머시브홀 3DGS 배경 검토. 참고: CMU mocap, VIVE OpenXR Unity passthrough 튜토리얼.
- 즉 Blender = 필터 처리 도구로 공식화. 박사님 지적: 첫 프레임 기준 log map은 180° 근처 랩/쿼터니언 반구 뒤집힘 주의, 구매 아바타면 강도 측정은 최종 아바타 기준, FBX 왕복 설정(leaf bone 끔, 스케일) 주의, 3DGS는 10/8에 한번 배제됐던 안.

**1주차 2번 완료 (2026-11-09):** 작업 폴더 `/Users/eugenesmac/Desktop/Personal Prj/Test/xr_filter_wk1/` (박사님 산출물 전용, 1107test.blend는 읽기만). extract_motion_json.py → mixamo_com_motion.json(65본×132f, quat_raw/continuous, 손목·머리·Hips 월드 m, Z-up), validate_motion_json.py, README.md. 테스트 클립 = 1107test.blend의 `mixamo.com` 액션(오른손 오버핸드 던지기, 60fps 확정, 2.2s → 선정 기준 5 미달, 테스트 전용). 놓는 순간 후보 53–54f(오른손목 11 m/s). 반구 반전 0, 정규화 오차 4e-8. 다음 = 3번 상체 13본 Wang 필터.

**1주차 3번 완료 (2026-11-09, 백그라운드 Blender만 사용, 원본 blend md5 불변):** 폴더 before/ after/ scripts/로 정리. scripts/cartoon_filter.py(numpy: log/exp map, σ²LoG 커널 edge 패딩, f0→σ=√2/(2πf0), numpy FK(Blender 대비 오차 <1e-6m), 강도·이분탐색). f0 1.11Hz, σ 0.202s. 강 gain 1.672(29.9%), 약 0.781(14.9%). 사본 after/1107test_filtered.blend에 throw_weak/throw_strong. Unity = 6000 확정.
- 핵심 발견: ① 놓는 '프레임'(속도 피크 53–54)은 유지되나 놓는 순간 오른손목 위치가 강 51cm/약 25cm 어긋나고 속도 11→15.8 m/s(최종본 3.4 "어긋남 없음" 가정과 충돌) ② 커널 ±49f가 대기 구간까지 번짐: f1에서 10cm, f15에서 30cm 오프셋 → 1.5초 대기 자세를 필터 '전에' 앞뒤로 붙여야 함 ③ 강도 %가 왼손목(비투척, 기준 변위 0.36m)에 지배됨(강: 왼 61%, 오른 16%, 머리 12%), 오른손목 %는 gain≈1.9 이후 감소(비단조) → 지표 재정의 필요 ④ 몸통: 가슴 기울기 차 최대 9.7°(f61), 척추 gain 0.5배면 6.6° ⑤ Head 본 회전 변화 40°, RightForeArm 61° → 관절 한계·자기 관통 검사 필요.

**2026-11-09 세션 종료 시점 (저장):**
- 비교 영상 after/video_side_by_side_1x.mp4 / _half.mp4 (강|약|원본, scripts/bg_render_video.py — Blender 5.x 영상은 image_settings.media_type="VIDEO" 먼저).
- 원본 1107test.blend 수정시각 13:32로 바뀜 — 제이드가 Blender 종료 시 저장한 것으로 추정(박사님 작업은 md5 불변 확인). 라이브 Blender는 꺼져 있음, 백그라운드로 충분.
- 결정 대기(교수님 안건 후보): ① 놓는 순간 상자 출발조건(받아들임/원본 고정/놓는 구간 gain 감쇠) ② 강도 지표 재정의(합산 비율/가중/절대 cm) ③ 대기 1.5초 필터 전 부착(박사님 권장) ④ Focus Vision 단독 vs PC 스트리밍 ⑤ 아바타·3DGS·장소 ⑥ IRB 제출일/보완 ⑦ 1027→1028 root 제외 의도.
- 다음 진입점: 1주차 4번 = throw_strong FBX → Unity 6000 Humanoid 나란히 재생·녹화 (Unity 프로젝트 생성 + unity-mcp 셋업 필요).

**2026-11-10 세션 (재시작 전 저장):**
- 새 동작 5개(Box Idle, Throw Object, Push, Dropping, Throwing) `scripts/motion_pipeline.py`로 처리(라이브 Blender MCP, 동작당 `motions/<slug>/after/<slug>_compare.blend`). 선택 = Dropping + Throwing → Unity.
- Unity 6000 프로젝트 `~/Desktop/Personal Prj/Test/unity/XRFilterCompare/` (batchmode로 생성, Hub에는 아직 미등록). Editor 스크립트: MotionImport(Humanoid, root bake), BuildCompareScenes(메뉴 XR Filter), CaptureCompare. 씬 Compare_throwing/dropping (강|약|원본|MIXAMO RAW). 원본=RAW 포즈 일치로 왕복 검증.
- 제이드 소감: 과장은 되는데 확 보이진 않음. Unity·Blender 포즈 차이는 프로그램 차이로 수용. 미팅 자료 `xr_filter_wk1/MEETING_1110.md` (오늘 미팅 논의용).
- 제이드가 unity-mcp(CoplayDev) 연결함 → Claude 재시작.
- **재시작 후 (2026-11-10):** Hub 등록(projects-v1.json 직접)·Hub로 열기, unity-mcp 연결 완료. Unity 오프라인 렌더(RecordCompare.cs)는 **팔 동작이 빠진 잘못된 영상** → 무효. 원인: 에디터에서 cam.Render() 연속 호출 시 스키닝 미갱신(MIXAMO RAW도 같이 빠져 왕복 검증으로 못 잡음). 교훈: 렌더 결과는 원본 데이터 수치(예: 손 높이)와 대조해 검증할 것. Unity 녹화는 제이드가 Play 모드로 직접.
- **Blender 비교 영상 완료:** `scripts/bg_render_compare_video.py` → `motions/<동작>/after/<동작>_blender_compare_{1x,half}.mp4`. ffmpeg는 시스템에 없음(imageio-ffmpeg via uvx).
- **노션 1110 정기미팅 정리 완료** (4139bc7d8fb6808ba895cc81881b89ec, 제이드 요청으로 작성 — 기존 연구 페이지는 여전히 읽기 전용): 절차·Graph Editor 보는 법·캡처·논의 0~3·아카이브. `.blend`는 노션 미지원 → zip. 제이드는 영상을 Google Drive "filter test" 폴더로 관리. 논의 0번 = Dropping은 숫자 기준 통과했지만 육안상 과장 약함(비율 지표 한계·느린 동작).
- **다음 진입점:** 1110 미팅 피드백 반영 → 강도 지표 재정의/상자 출발 조건/대기 구간 결정, Unity Play 녹화(제이드), 필요 시 Blender 영상 Drive 업로드.
- unity-mcp 주의: Unity 재시작 시 Claude Code의 UnityMCP 등록을 지움("Removing all UnityMCP registrations") → `claude mcp add --scope user --transport http UnityMCP http://127.0.0.1:8080/mcp`로 복구. 서버(8080)가 꺼져 있으면 ECONNREFUSED → MCP 창 Start Server 또는 `uvx --from mcpforunityserver==10.3.0 mcp-for-unity --transport http --http-url http://127.0.0.1:8080 --project-scoped-tools`. 세션 중 붙이면 `/mcp` Reconnect 필요. MCP 창의 Configure 버튼은 누르지 말 것.

**1110 교수님 피드백 (tiro 스크립트 PDF `~/Desktop/1110 김하연 교수님 미팅.pdf`, 2026-11-16 읽음; tiro 링크는 로그인 필요라 직접 못 읽음 → PDF로 받을 것):**
- 강·약 구분 안 보임 → **훨씬 세게**(σ 작게, gain 크게, 관절별 가중치 — 특히 어깨·허리). "어색해도 됨, 우리는 어색한 걸 원하는 걸지도". 한계 = 손이 갑자기 튀거나 "버그다" 느낌만 X. 시간(속도)은 건드리지 말 것.
- 강도 = 골반 기준(걷기 제거) max|필터손−원본손| ÷ 원본 손의 시작자세 대비 최대 거리, 양손목+머리 평균. 클립 전체 적용 + 놓는 프레임 중심 종 모양 집중(교수님도 "될지 모름", 선택).
- 상자 = 놓는 순간 그 손 위치에서 출발(사실상 "그대로 둔다"; 해석 확인 필요).
- **0번(최우선) 프레임 표시 도구**: 양손목 거리+손목 속도 곡선, 거리가 벌어지기 시작하는 첫 프레임 자동 제안. 목적 = 놓는 프레임(예측 시작점) 흔들림 방지, 눈 vs 그래프 비교.
- **파이프라인 정리가 기본**: 손으로 물건 다루는 Mixamo 동작은 죄다 한 폴더 → 자동 표(동작명·길이·기준 통과·골반 기준 손목 최대 가속도 순위). Dropping이 하위면 가설 맞음 → 제외. 목표 12개(16 포기 가능). 블렌딩은 리스크 → 필요 여부·Mixamo 이름만 기록.
- 필터 표: gain/강도/놓는 프레임 손목 위치·속도 차/관절 각속도 배수 + 눈 체크(팔 몸 관통, 클립 시작 시 팔 미리 움직임).
- 비공식 파일럿 3~4명(제이드·교수님 포함 OK). 1117 미팅 페이지 41a9bc7d8fb6809c9438ff9c46ab2d6a.

**2026-11-17 새벽 (1117 미팅 준비, 2주차):** 상세는 `xr_filter_wk1/PROGRESS.md`·`wk2/FEEDBACK.md`, 결과는 노션 1117 페이지(41a9bc7d8fb6809c9438ff9c46ab2d6a, 제이드 요청으로 작성).
- 필터 v2 확정 = S2-b(첫 프레임 기준 log map, σ×0.6, 몸통2.0/팔0.6, 대기 1.5초 유지). 약 g1.5 / 강 g3.7 잠정 / 백업 g3. 레스트 기준 log map은 팔 360° 랩 버그 → 쓰지 말 것. g4부터 다시 180° 초과.
- 놓는 프레임: Throwing EYE 122f, 상자 해제는 규칙 108f(속도 피크 후 50% 이하 첫 프레임) + 속도 = 원본 방향×원본 속도×경로비율(≈1+강도). 제이드는 "눈대중보다 계산 근거" 선호.
- 일괄 파이프라인(run_batch/bg_batch_extract 재귀+manifest/rank_candidates), Mixamo 127개 순위(Dropping 45위). Unity Play 자동 녹화(PlayRecorder, RECORD_ON 플래그) — Unity 창이 뒤면 멈추므로 runInBackground 필요. Blender 씬 음수 프레임 불가 → FBX 내보낼 때 키 +90 이동.
- 협업 방식: 큰 단계마다 Blender/Unity 체크포인트(CP)로 제이드가 눈으로 확인 → 피드백. Blender는 버전마다 컬렉션으로 묶어야 눈 아이콘으로 토글됨(아마추어 눈만 끄면 메시 남음). 노션엔 "시도→문제→수정" 과정이 보이게.

**2026-11-17 오전 (1117 미팅 직전 마무리, 세션 종료):**
- 후보 선정: CP2 v1(상위15+하위2)은 실패 — 카테고리 이름 기준·반경 1m 때문에 중복·놓는 순간 없는 동작이 섞임. CP2 v2 = "물체가 손을 떠나는가"로 30개 직접 선정 + 자동 경고(SEATED/MULTI/SHORT/LONG/RAD>2m/FAM), `scripts/cp2v2_list.py`·`bg_build_cp2v2.py` → `wk2/checkpoints/CP2v2_candidates.blend`. 결정 기록 `wk2/ranking/cp2v2_selection.csv`. **최종 12개 확정**(던지기 7: throwing·throw_in·baseball_pitching c9cbdd1a·frisbee_throw·goalkeeper_pass·football_hike·dribble / 내려놓기·쏟기·옮겨놓기 3 / 받기 2). 예비: push_start, pull_heavy_object(+시작·멈춤 블렌딩), baseball_catcher(되던지기만 자르기). 제외 클립은 삭제 말고 아카이빙(숨김 컬렉션).
- 눈 확인: 약·g3·g3.7 모두 팔 몸 관통 없음. g3.7은 오버슈트가 더 보일 뿐.
- 노션 1117 페이지 교수님 공유용으로 완성(요약 표, 섹션별 왜/한 것/해석, 논의 1~10 태그, 다음 주 계획 1~5). 자료 링크 callout = Drive 공유 폴더(13z21YpwtPIyG-7kKbJn4kco_BL6tpoa0, 영상+zip 7개, 제이드가 직접 업로드) + 노션 첨부 3_scripts_results.zip. zip 원본 `~/Desktop/xr_research_1117_zip/`.
- 업로드 한도: 노션 파일당 5MiB, Drive MCP create_file 10MB → 큰 파일은 제이드가 수동 업로드. 메일 발송 도구 없음(Mail.app 계정 미설정).
- **다음 진입점:** 1117 교수님 피드백 반영 → 12개 놓는 프레임 계산(50% 규칙) → 12개 필터 적용·강도 표 → throw_in 이동 고정·wheelbarrow 자르기·받기 놓는 순간 정의 → Unity 12개 배치 → 파일럿 3~4명.

**1117 교수님 피드백 (카톡, 노션 1117 페이지 "1117 피드백 (카톡)" 토글, 2026-11-26 캐치업):**
- 진단: 지금 결과는 '과장'이 아니라 '세게 던짐'(손 빨라짐+상자 멀리) → 현실 규칙에서도 자연스럽다는 답이 나올 것. 원하는 것 = "몸짓은 오바인데 결과는 똑같은" 과장.
- 방향 전환: 12개가 거의 던지기 → 물체를 상자→**공**으로, 캐릭터가 공 던지는 장면.
- 이번 주 최소 과제(Throwing 1클립만): ① 공으로 교체 ② 놓는 시점 = 손이 제일 빠를 때(SPEED_PK) ③ 원본·약·강 모두 공이 똑같이 날아감 — 놓는 순간 과장 빼서 손 위치·속도 원본과 일치(시간 변화 gain) ④ 과장은 던지는 구간 말고 준비·마무리 동작에만. ③④는 지난주 요청인데 미적용이었다고 지적. 결과 영상으로.
- 1저자로 주도적으로 더 나가도 됨(교수님은 방향 잡기·스톱 역할). IRB 곧 나옴, 대면 미팅 때 논의.
- 1117 페이지의 "다음 주 계획"(12개 확장)은 보류됨.

**2026-11-27 새벽 (1128 미팅 준비, 3주차):** 상세는 `xr_filter_wk1/PROGRESS.md` 2026-11-27 항목. 노션 1128 정기미팅(4249bc7d8fb680e0a30eeae3402a780a)에 초안 작성(상단 "초안(케이스 선택 전)" callout).
- 교수님 최소 과제 완료: 공, 놓기 98f(손 속도 피크), 구간 gain(정점~놓기 과장 0)으로 놓는 순간 손·공 원본과 동일(Blender 0.00cm, Unity 공 속도 ±1%), 준비·마무리만 과장.
- 케이스 C1~C5 비교 영상·표 준비, 제이드가 하나 골라 확정 예정. 핵심 발견: Throwing은 언더핸드 → 98f면 공이 낮게 깔림(C4=108f 대안), 준비 과장 vs 정점 직전 팔 툭 트레이드오프(C5 절충).
- 제이드 선호: Blender/Unity는 앱을 열어서 실행(백그라운드 X). 테스트는 여러 케이스 만들어 비교 → 제이드가 픽. Unity는 MCP 없이 `-executeMethod W3Pipeline.RunAll`(GUI)로 씬+녹화 자동화 가능.

- 2026-11-27 아침: 1128 미팅 최종안 = Throwing C7_boost3 (던지기 구간 과장 0, 준비 gain×3, 공 동일 궤적). 노션 1128 확정 반영. 남은 것: Drive 링크(제이드 수동), 미팅 후 part B.
- 2026-11-27: IRB 아직 미승인. 최종 제출본 계획서 = ~/Downloads/01_신규심의신청서_인간대상연구_김하연_ver.1/03_연구계획서...hwp (pyhwp+six로 텍스트 추출). 일정 = 승인 후 1~3주 파일럿, 4~5주 수정, 6~10주 본실험, 11~12주 분석, 3월 중순 투고. 계획서는 물체=상자·사건 다양성·강도=최대이탈비율 → 공/구간gain 전환과 충돌(노션 1127 논의 5~7). HMD 실험 앱은 미착수 → 승인 전 두 갈래(자극/앱) 동시 진행 제안.
- 2026-11-27 미팅 결과(티로 전사 2부, 노션 1127 페이지 feedback 속성 + 페이지 댓글 링크): 98f·월드 손목속도 고정, 8.6배 각속도 OK(2배 규칙 기각 사유를 설계서에), 강도=준비구간 이탈 기준·동작별 gain 조정, 동작=놓는 사건 있는 동작(떨어뜨리기 제외, 던지기 오버/언더/사이드 변주 + 부족하면 굴리기·내려놓기). **핵심 지시: 공식(C7) 고치지 말고 어떤 동작이든 넣으면 되는 파이프라인 먼저 → 12개 전부 적용해 영상 나열**(성패 무관), 그 결과로 공통 공식 조정. IRB는 교수님 제출 지연으로 12월 심사 예정, 변경 보고는 필수 아님 판단 → 연구 디벨롭 계속. 다음 미팅 2026-12-01(화) 10:45 대면.

**2026-11-30 (1201 미팅 준비, 4주차 착수):** 플랜 `xr_filter_wk1/wk4/PLAN_1201.md`. 결과 정리 노션 = 1201 정기미팅 4289bc7d8fb680b48a6ad4b31606bbb5 (제이드 지정). 범용 코어 `scripts/w4_core.py`(손 자동 판별·구간 자동·C7 상대값 일반화: 0구간 [APEX-10, REL+4], RD16/RU30, 준비×3, 약1.5/강3) — throwing에서 1128 C7 수치 그대로 재현 확인. 후보 스캔 `wk4/candidate_scan.md`.
- 2026-11-30 1127 티로 재대조로 보강(상세 PROGRESS.md): 아바타 스킨으로 시각 문제 완화 가능·참가자 수용이 최대 우려, 공 S&S 보류, 논문 세부 기여 = 필터 변형 과정+공식 공개, 설계서 수정 TODO(2배 규칙 기각 사유 등). "관찰 거리 재설정"은 노션 논의 4와 대조해 맞음. 논의 8(승인 전 실험 앱 범위·비공식 파일럿)은 미답 → 1201 재상정.

**2026-11-30 저녁 (1201 준비 완료분):** 범용 파이프라인(w4_core/build_cp_w4/run_w4_batch/make_w4_grid/export_fbx_w4 + Unity W4Pipeline) 완성, 12개+예비3 적용·영상, 노션 1201 초안 업로드(검토 전 callout). 핵심 결과: 놓는 순간 손·공 차이 0 전부, 경고 없음 3/12, 실패 유형 4개(놓는 시점 오버핸드 / 회전 180° 초과 / 구간 검출 / 과장량 편차). 대안 '손목 수평 속도 피크'가 오버핸드 개선. 상세 PROGRESS.md 2026-11-30 저녁.
- **2026-11-30 22시 세션 저장 — 다음 진입점:** 제이드 할 일 대기 = ① 노션 1201 초안 읽기 ② 12개 확정(11번 c9cb479d=떨어뜨려 차기, 넣을지 판단) ③ 눈 체크(`~/Desktop/xr_research_1201_videos/동작별/`) ④ Drive 업로드(183MB) → 링크 받아 노션 자료 callout에 추가 ⑤ 초안 callout 삭제. 12개 바꾸면 `scripts/run_w4_batch.sh <slug...>` → export_fbx_w4 → Unity `-executeMethod W4Pipeline.RunOnly`(Captures/W4_ONLY.txt) → encode_unity_w4.sh → make_w4_grid.py. 미팅 2026-12-01 10:45 대면. 미팅 후 = 논의 1~3 반영(수평속도 놓기, 동작별 gain 자동+회전 175° 상한, 준비 구간 상한) 후 12개 재실행.
- **2026-12-03:** 1201 미팅이 12/3(수) 14:00 온라인(Meet)으로 연기됨 → 노션 페이지 제목·날짜 "1203 정기 미팅"으로 변경. 제이드 발표 메모 `wk4/TALK_1201.md`. Drive 업로드는 미팅 후로 미룸.
- **1203 직전 복기:** 11·12(placing_ball)는 발차기 동작 → 제외 제안. 동작 선정 실수 재발 방지 = [[feedback_xr_motion_selection]]. 다음 진행 순서 노션 개인 페이지 42b9bc7d8fb68124888cc3eb1a067230 (동작 풀 재정비 → 규칙 A→C→B 순 → 재실행·눈체크 → 설계서).
- **2026-12-03 세션 종료 시점:** 미팅 직전 저장. 다음 세션 진입점 = 1203 미팅 티로 전사(PDF) 받아 결정 사항을 개인 페이지 + 1203 노션 feedback에 반영 → 동작 풀 재정비(제이드 눈 선정). 이번 세션 1203 페이지 작업: 날짜·제목 변경, 설계서 수정 3항목 보강, 영상 파일 읽는 법 callout, Drive 링크(1imourIgg9AjIxeul4D-mA_af_EK-7Taw), 동작 선정 섹션 분리, 11·12 제외 제안, 초안 callout 삭제.

**1203 미팅 결과 (2026-12-07 반영, 상세 PROGRESS.md 2026-12-07):** 살림 1·5·6·9·10·11(발차기지만 OK) / 조정 2·3·4 / 제외 7·8·12 → 2~3개 교체. 동작별 조정 허용(공식 모양·조정 변수 동일, 상한 안, 부록 표). 12개 1차 완성 → 자극 스톱 → Unity VR 실험 앱 프로토타입(Quest 3 구현용, VIVE 본실험). IRB 서류는 12개 확정 후 한 번에. 다음 미팅 2026-12-08(화) 10:45 대면.
- **2026-12-07 세션 종료:** 1208 준비는 미착수(제이드 결정 3개 대기: 11번 발차기 포함·공 출발 조건 / 교체 후보 방향 / 오늘 범위). 디브리핑 초안 체크 완료(공으로 교체, 결과 동일 조건 추가, 과장 7점 문항, 공 S&S 충돌, hwp 원문 대조 남음) — 상세 PROGRESS.md 12/7.

## 2026-12-08 새벽
- PADFIX·수평 놓기 규칙 제이드 확인 → 기본값. 5번 goalkeeper_pass 공 궤적은 "낮게 날다 착지"로 후순위 수정.
- Mixamo 추가 검색 결과 던지기 사실상 소진(신규 Casting Spell 1개뿐, 부적합 가능성). 2·3·4는 ROM 기준 gain 조정으로 살리는 방향.
- Unity 실험 앱 1차 골격 완성: XRFilterCompare/Assets/Experiment/, 씬 Experiment_Main, 자동 테스트 통과. 다음 = 제이드와 결정 항목(캐릭터 방향·거리·만화 규칙·누락 처리) → OpenXR 연결.
- 12/8 미팅 전 노션 1208 최종화(캡처·실험 영상 5개·결론, 초안 제거). 만화 규칙 연출은 교수님께 질문. 미결: 캐릭터 방향·거리/눈높이·누락 트리거 처리. 다음 = 1208 피드백 반영 → OpenXR 연결.
- Unity 운영 팁: 에디터 열린 상태에서 Captures/EXP_TRIGGER.txt에 "autopilot"/"build" 쓰면 원격 실행. 강제 종료 시 다음 실행에 "Scene Backup" 창이 떠서 멈춤(Keep Backups). 스크린샷(screencapture)은 Ghostty 화면녹화 권한 창을 띄우므로 쓰지 말 것.

## 1208 미팅 결과 (전사 ~/Desktop/1208 김하연 교수님 미팅.txt, 2026-12-23 읽음)
- 3DGS 실사 배경 취소 → Unity로 가상 방 직접 제작(방 크기·벽·캐릭터 위치·바닥·주요 가구만 실제와 맞춤, 사진 텍스처·잡동사니 X). 아바타와 방의 렌더링 품질·디테일 수준을 맞출 것(너무 단순하면 게임 테스트장처럼 보임).
- 장소 = 이머시브 홀 우선(스크린 반대, 가구 있는 방향). 현장 사진 → 씬.
- 패스스루 = 유지하되 파일럿에서 비교가 유효하면 보조 통찰, 아니면 제외(가상 방 그대로 진행). 주 실험은 가상 방.
- 아바타 2~3개 + 배경 후보 → 교수님 구매(Unity 에셋 스토어 우선). 스킨 씌운 상태에서 동작 검토(관절 꺾임 동작도 바로 빼지 말 것). 씬 완성 먼저.
- 매주 논문 1편 같이 읽기. 이번 주부터 Quest로 확인(기기는 학과 사무실 장비실). 사례비는 중도 이탈 시 시간 비례.
- 교수님 강조: 실험이 단순해져도 OK, 대신 결과를 심리학·인지과학·애니메이션 이론으로 깊게 해석 + 독창적 통찰(새 만화 규칙 명명 등).
- 12/15 미팅은 시험 기간으로 쉼. 12/8~12/22 구현 진척 없음.
- 2026-12-23 미팅 준비: 노션 1223 정기미팅 43e9bc7d8fb681d39d86f47f253281fb 초안(숙제 상태·기기 수령·일정 역산안 12/24~1/9 프로토타입 / 1/12~ 파일럿 / 1/26~2/13 본실험 / 3월 중순 투고·첫 논문 Slater 2009 제안). Unity 프로젝트는 Built-in 파이프라인·XR 패키지 없음(Quest 위해 URP·OpenXR 전환 필요).
