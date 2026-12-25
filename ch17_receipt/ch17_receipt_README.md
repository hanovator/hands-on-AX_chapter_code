# 17장 묶음 · 재무 AX: 영수증 정산 (`jobs/receipt`)

공통 골격(`axcore_skeleton.zip`) 위에 얹는 17장 job입니다. 뼈대 파일은 하나도 바꾸지 않습니다.

1. `axcore_skeleton.zip`을 푼 폴더에 이 압축을 그대로 풉니다. `axcore_proj/` 아래에 아래 파일만 더해집니다.
   - `jobs/receipt/`: 교체 지점 7개(`spec.py`), 정산 정책, 정산 대장, 가짜 판단기, 평가 사례 6건, 시연(`run.py`), 가정(`ASSUMPTIONS.md`)
   - `samples/receipt/`: 합성 영수증 6장과 OCR 결과 캐시, 생성 스크립트(`python -m samples.receipt.make_samples`)
   - `tests/test_receipt_job.py`, `tests/test_receipt_ocr.py`
2. `axcore_proj` 폴더에서 `python -m pytest -q`로 확인합니다(뼈대 36개 + 17장 22개). Tesseract를 설치하지 않았으면 실제 OCR 테스트 2개는 건너뜁니다(skipped).
3. 시연: `python -m jobs.receipt.run`(가짜 판단기), 실제 모델 평가: 폴더 최상위에서 `python live_check.py --jobs receipt --repeat 3`.
