# 2장. 개발 환경과 첫 번째 에이전트 예제 코드

## 들어 있는 파일
- `src/app.py`: 2.2.2의 첫 번째 에이전트와 2.2.4의 메시지 흐름 출력
- `requirements.txt`: 책에서 확인한 패키지 버전
- `.env.example`: API 키와 모델 이름 설정 예시

## 실행 방법
```bash
uv venv -p 3.12 && source .venv/bin/activate   # Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
cp .env.example .env                            # 파일을 열어 본인 API 키 입력
python src/app.py
```
버전을 고정한 이유: `langchain-openai` 1.6.3부터는 gpt-6 모델에 도구를 붙이면 호출하는 API가 바뀌어 `.content`가 문장이 아니라 목록으로 나옵니다.
