# 18장 묶음 · 법무 AX: 계약서 위험 조항 검토 (`jobs/contract`)

공통 골격(`axcore_skeleton.zip`) 위에 얹는 18장 job입니다. 뼈대 파일은 하나도 바꾸지 않습니다.

1. `axcore_skeleton.zip`을 푼 폴더에 이 압축을 그대로 풉니다. `axcore_proj/` 아래에 아래 파일만 더해집니다.
   - `jobs/contract/`: 교체 지점 7개(`spec.py`), 플레이북, 조항 나누기, 가짜 판단기, 평가 사례 6건, 시연(`run.py`), 가정(`ASSUMPTIONS.md`)
   - `samples/contract/`: 합성 계약서(텍스트, 스캔본, 2쪽이 빠진 스캔본)와 OCR 결과 캐시, 생성 스크립트(`python -m samples.contract.make_samples`)
   - `tests/test_contract_job.py`
2. `axcore_proj` 폴더에서 `python -m pytest -q`로 확인합니다(뼈대 36개 + 18장 20개). Tesseract를 설치하지 않았으면 실제 OCR 테스트는 건너뜁니다(skipped).
3. 시연: `python -m jobs.contract.run`(가짜 판단기), 실제 모델 평가: 폴더 최상위에서 `python live_check.py --jobs contract --repeat 3`.
