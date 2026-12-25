# 10장. Human-in-the-loop와 실행 제어 예제 코드

## 들어 있는 파일
- `ch10_human_in_the_loop.ipynb`: 본문 실행 예제를 절 순서대로 모은 노트북
- `ch10_mail_time_travel.py`: 10.4 마케팅 메일 생성기 전체 코드. `python ch10_mail_time_travel.py`로 실행합니다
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
