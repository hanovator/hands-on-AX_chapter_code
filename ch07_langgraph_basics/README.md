# 7장. 랭그래프 핵심: 상태·노드·엣지 예제 코드

## 들어 있는 파일
- `ch07_LangGraph.ipynb`: 본문 실행 예제를 절 순서대로 모은 노트북
- `requirements.txt`: 책에서 확인한 패키지 버전(14·17·18장 실습과 같은 환경)
- `.env.example`: API 키 설정 예시

## 실행 방법
```bash
uv venv -p 3.12 && source .venv/bin/activate   # Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
cp .env.example .env                            # 파일을 열어 본인 API 키 입력
jupyter notebook
```
노트북은 위에서부터 차례로 실행합니다. 셀 일부는 앞 셀에서 만든 그래프나 함수를 이어서 씁니다.
