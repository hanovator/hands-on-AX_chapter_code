# 『Hands-on AX』 장별 실습 코드

장마다 폴더 하나에 실습 코드가 들어 있습니다. 각 폴더의 README에 설치와 실행 순서가 있습니다.

| 폴더 | 장 |
|---|---|
| `ch07_langgraph_basics/` | 7장. 랭그래프 핵심: 상태·노드·엣지 |
| `ch08_agent_structure/` | 8장. 에이전트 실행 구조: 반복·판단·분해 |
| `ch09_persistence/` | 9장. 상태 지속성과 재개 실행 |
| `ch10_human_in_the_loop/` | 10장. Human-in-the-loop와 실행 제어 |
| `ch14_axcore_skeleton/` | 14장. AX 에이전트의 공통 실행 구조 (공통 골격) |
| `ch15_folder_search/` | 15장. 전사 공통 AX: 문서 검색과 근거 답변 |
| `ch16_commerce_analysis/` | 16장. 데이터 분석 AX: 매출 변화 원인 분석 |
| `ch17_receipt/` | 17장. 재무·회계 AX: 영수증 인식과 정산 처리 |
| `ch18_contract/` | 18장. 법무 AX: 계약서 위험 조항 검토 |

## 7~10장

폴더마다 따로 실행합니다. `.env.example`을 `.env`로 복사하고 OpenAI API 키를 넣은 뒤 노트북을 위에서부터 차례로 실행합니다.

## 14~18장

5부 실습은 14장의 공통 골격 위에서 돌아갑니다.

1. `ch14_axcore_skeleton/` 폴더를 작업 폴더로 씁니다.
2. 15~18장 폴더 안의 `axcore_proj/`를 작업 폴더의 `axcore_proj/` 위에 그대로 덮어 복사합니다. 겹치는 파일이 없어서 여러 장을 함께 얹어도 됩니다.
3. 작업 폴더의 `axcore_proj/`에서 `pip install -r requirements.txt`로 패키지를 설치하고 `python -m pytest -q`로 확인합니다. 15장은 `jobs/folder_search/requirements.txt`도 설치합니다.
4. API 키 없이 `python -m jobs.<job>.run`으로 가짜 판단기 흐름을 볼 수 있습니다. 실제 모델(`openai:gpt-6-luna`)로 평가 사례를 돌리려면 작업 폴더에 `.env`를 만들고 `OPENAI_API_KEY`를 넣은 뒤 `python live_check.py --jobs <job> --repeat 3`을 실행합니다.
