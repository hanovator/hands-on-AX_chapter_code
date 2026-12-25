# 8장. 에이전트 실행 구조: 반복·판단·분해 예제 코드

## 들어 있는 파일
- `ch08_agent_structure.ipynb`: 본문 실행 예제를 절 순서대로 모은 노트북
- `ch08_slot_filling_cli.py`: 8.1.1 슬롯 필링 예제를 터미널에서 대화형으로 실행하는 스크립트(노트북에서는 위젯 버전을 씁니다)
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
