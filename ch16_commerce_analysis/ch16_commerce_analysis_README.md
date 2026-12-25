# 16장 묶음 · 데이터 분석 AX: 매출 변화 원인 분석 (`jobs/commerce_analysis`)

공통 골격(`axcore_skeleton.zip`) 위에 얹는 16장 job입니다. 뼈대 파일은 하나도 바꾸지 않고, 새로 설치할 패키지도 없습니다.

1. `axcore_skeleton.zip`을 푼 폴더에 이 압축을 그대로 풉니다. `axcore_proj/` 아래에 아래 파일만 더해집니다.
   - `jobs/commerce_analysis/`: 교체 지점 7개(`spec.py`), 지표 계산(`metrics.py`), 읽기 전용 SQL 실행기(`readonly_sql.py`), 분석 기준(`policies.py`), 모델이 읽는 DB 안내(`skills/zmall-orders-db/SKILL.md`), 가짜 판단기, 평가 사례 10건, 시연(`run.py`), 가정(`ASSUMPTIONS.md`), 원고 그림 스크립트(`book_examples/`)
   - `samples/commerce_analysis/`: 합성 주문 DB(`zmall_orders.db`)와 생성 스크립트(`python -m samples.commerce_analysis.make_samples`)
   - `tests/test_commerce_analysis.py`, `tests/test_commerce_analysis_samples.py`
2. `axcore_proj` 폴더에서 `python -m pytest -q`로 확인합니다(뼈대 36개 + 16장 171개 = 207개).
3. 시연: `python -m jobs.commerce_analysis.run`(가짜 판단기, API 키 불필요)
4. 실제 모델 평가: 폴더 최상위에서 `python live_check.py openai:gpt-6-luna --jobs commerce_analysis --repeat 3`. 책의 실행 결과는 이 모델로 확인했습니다. 모델 이름을 빼면 기본 모델(`jobs/__init__.py`의 `DEFAULT_MODEL`)로 돌립니다.
