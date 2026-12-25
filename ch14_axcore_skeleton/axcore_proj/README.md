# axcore · Hands-on AX 공통 골격

『Hands-on AX』 14장에서 만드는 공통 실행 골격과 새 실습 템플릿이에요.

- **사용법과 설계 설명:** `docs/GUIDE.md`

```bash
uv venv -p 3.12 && source .venv/bin/activate   # Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
python -m pytest -q              # 전체 테스트 (골격 변경 감지 포함)
python -m jobs._template.run     # 새 실습 템플릿(비품 신청) 시연, API 키 불필요
python -m examples.ch14_without_skeleton   # 골격 없이 만들면 생기는 일 (14장 도입, .env 키 필요)
cd .. && python live_check.py --repeat 3   # 실제 모델로 모든 job 평가 (.env 키 필요)
```

실제 모델을 쓰는 명령은 `axcore_proj/` 바깥 폴더(`live_check.py`가 있는 곳)의 `.env`에서 `OPENAI_API_KEY`를 읽어요.
Tesseract 한국어 데이터가 없으면 OCR 테스트 1개는 건너뛰어요(35 passed, 1 skipped).

| 경로 | 내용 | 고쳐도 되나 |
|---|---|---|
| `axcore/` | 공통 골격 | 그대로 쓰는 것을 권장. 고쳤다면 `python -m tools.update_lock`으로 잠금 파일 갱신 |
| `axtools/ocr.py` | 공용 OCR 어댑터(이미지 입력을 쓰는 실습용) | 위와 같음 |
| `jobs/_template/` | 새 실습의 출발점(비품 신청 확인) | 직접 고치지 말고 복사해서 사용 |
| `examples/` | 14장 도입 예제(골격 없이 만든 에이전트) | 자유 |
| `jobs/<새 job>/` | 직접 만드는 실습 | 자유 |
| `samples/` | 실습 장 job의 합성 데이터(뼈대에는 비어 있음) | 새 job은 `samples/<job>/` 추가 |
