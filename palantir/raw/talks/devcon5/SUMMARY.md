# DevCon 5 종합 해설 (10편, 총 146분 13초)

근거: `/home/palantirkc/work/palantir-devcon5/transcripts/` 10개 파일 전체를 직접 읽은 결과. Transcript는 Vertex AI `gemini-3.8-flash`의 받아쓰기이므로 사람 이름·고유명사 철자는 틀릴 수 있다.

## 한 문장 요약
DevCon 5는 "프롬프트 한 줄짜리 데모가 아니라, 온톨로지 위에 agent를 겹겹이 쌓아 실무 업무를 자동화하는 방법"을 보여준 회차다. AI FDE가 agent를 만들고, Orchestrator가 오래 걸리는 실행을 맡고, Ontology가 사람과 agent의 공용 기반이 된다.

## 세션별 내용
| # | 세션 | 핵심 |
| -: | :--- | :--- |
| 1 | Hype Reel (3:03) | AI FDE의 Logic 생성·수정, Orchestrator, Scenarios, SuperRepo 예고. 고객이 2일 만에 뉴스 API → 영향 판단 → 완화안 제안 agent 체인을 AI FDE로 구축 |
| 2 | Akshay Krishnaswamy 개막 (6:50) | 5번째 DevCon(약 15개월). 코딩 agent의 레버리지(고대역 context 전달, 명확한 검증 기준, 피드백 기반 최적화)를 기업 운영에 옮기는 방법. 단순 자동화는 "beta", 고유 지식으로 만드는 가치가 "alpha". 통합·오케스트레이션·검증이 agent가 구성할 수 있게 바뀌어야 한다 |
| 3 | AI FDE (15:57) | 안전 사고 triage 시나리오. AI FDE가 Ontology를 탐색해 Logic 함수 초안, eval suite(10개 케이스)를 만들고, 첫 실행에서 9/10 실패 → 프롬프트 수정 후 90% 통과. 사용자 피드백(SEV_HIGH → CRITICAL)을 Ontology 객체로 저장해 eval 케이스로 되돌리는 루프. "agent가 agent를 만든다": 모호한 피드백을 되묻는 quality gate agent. 신규: Workshop 앱·Automate 생성, 자동 모드 전환, context 관리, Solution Design 계획 |
| 4 | Enterprise Automation (16:49) | **Orchestrator** 발표. 미국 의료 보험 사전승인(prior authorization) 시연. 장기 실행(며칠~수개월), checkpoint 기반 내구성, 중단·재개(interruptibility), 추적성. 핵심은 `await` 조건(Ontology 상 값이 null이 아니게 될 때까지 실행 중단, 5분 내 충족 안 되면 자원 반환). agent가 필요한 정보를 자유 텍스트 대신 Ontology 객체로 요청. Object Set Watcher(실시간 갱신 OSDK/Workshop), 로그·P99·토큰 관측 |
| 5 | Ontology Foundations (16:54) | 수술실 일정 앱: voice agent가 Scenarios에서 대안 3개 생성 → 관리자 승인·merge → 환자에게 아웃바운드 전화(본인 확인, 타인 정보는 HIPAA로 거부). 신규 가드레일: **Object Security Policies**(행·속성 단위), Transactions(여러 action을 전부 성공 또는 전부 취소), voice agent 네트워크·모델 geo 보안 |
| 6 | Developer Experience (8:18) | **Foundry CLI와 SuperRepo**: 8초 만에 ontology 정의·함수(Python/TypeScript)·React/Vite 앱을 한 repo에 생성. Embedded Ontology가 노트북에서 로컬 실행. 코드 변경이 SDK 재생성과 앱까지 자동 전파되고, 속성을 지우면 React 앱에 컴파일 오류가 즉시 표시됨 |
| 7 | Mindkit (10:29) | 영상 안에서는 **AI Hivemind**라 부름. 재난 대응 계획 시나리오에서 agent 팀을 즉석 생성: 아이디어 생성 → 비판 agent가 정제 → 계획 작성 → 실행 가능한 Gantt로 변환. 결과 전부 Ontology에 기록. 반복 정제를 "annealing", 실행은 AI FDE에 인계. 아직 미완성 기능임을 명시 |
| 8 | Multimodal Data Plane (18:13) | Ted가 설명. 3개 기둥: 코어(lineage·orchestration·security), 저장(Virtual Tables, 네이티브 Iceberg), 컴퓨트(Flink, 단일 노드 Polars/DuckDB/DataFusion, Spark, 외부 federated compute). 새 SQL console(데이터셋·Ontology 질의, `CREATE TABLE`, 함수로 게시), 쿼리 엔진 Furnace. Snowflake 연산을 Pipeline Builder에서 선택하는 federated compute 시연 |
| 9 | Advanced Ontology (24:39) | Landon Carter. Ontology 설계 4원칙: domain-driven design, DRY(Rule of Three), Open-Closed, PECS. 기능: interfaces(다중 상속), structs·reducers·struct main fields, derived properties, 행·셀·하위 셀 보안, entity resolution, object-backed link types |
| 10 | Army Software Factory (25:01) | 레거시 SAS 예측 모델을 Foundry transform으로 변환. 5단계(분해 → 경고 → 정찰 → pseudocode 디코딩 → 인코딩). 약 2주에 모델 전체 이관, 6개 파일 처리에 1시간. 모범 사례: Ontology를 지식 저장소로, 관심사 분리, context 선별, 적대적 검토, 사람을 루프에 유지 |

## 흐름
1. 만들기: AI FDE가 Logic·eval·Workshop·Automate를 생성(#3, #6).
2. 실행하기: Orchestrator가 오래 걸리는 사람·agent 협업을 내구성 있게 실행(#4).
3. 안전하게 하기: Scenarios, Object Security Policies, Transactions(#5).
4. 확장하기: agent 팀 생성(Hivemind #7), 대규모 코드 이관(#10).
5. 기반: Multimodal Data Plane(#8)과 Ontology 설계 원칙(#9).

DevCon 6의 Orchestrator·Agent Engine·Scenarios·SuperRepo는 DevCon 5에서 예고·발표된 것의 후속이다.

## 주의
- 영상 길이는 playlist 페이지가 아니라 Vertex의 응답으로 확인했다(playlist 표시는 한 칸씩 밀려 있었음).
- #4, #6, #9, #10 일부 구간은 chunk 겹침 때문에 중복 문장이 남아 있을 수 있다.
