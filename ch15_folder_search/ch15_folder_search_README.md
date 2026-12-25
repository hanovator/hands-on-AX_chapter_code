# 15장 묶음 · 전사 공통 AX: 문서 검색과 근거 답변 (`jobs/folder_search`)

공통 골격(`axcore_skeleton.zip`) 위에 얹는 15장 job입니다. 뼈대 파일은 하나도 바꾸지 않습니다.

1. `axcore_skeleton.zip`을 푼 폴더에 이 압축을 그대로 풉니다. `axcore_proj/` 아래에 아래 파일만 더해집니다.
   - `jobs/folder_search/`: 교체 지점 7개(`spec.py`), 파일 읽기·검색(`folder.py`), 가짜 판단기, 평가 사례 10건, 시연(`run.py`), 시연용 설정(`settings.py`), 가정(`ASSUMPTIONS.md`), 추가 패키지(`requirements.txt`)
   - `samples/folder_search/`: 합성 문서 7개(`files/`)와 생성 스크립트(`python -m samples.folder_search.make_samples`)
   - `tests/test_folder_search.py`
2. `cd axcore_proj && uv pip install -r jobs/folder_search/requirements.txt`로 오피스 파일 변환(markitdown)과 numpy를 설치합니다.
3. `python -m pytest -q`로 확인합니다(뼈대 36개 + 15장 11개).
4. 시연: `python -m jobs.folder_search.run`(가짜 판단기), `python -m jobs.folder_search.run --live`(실제 모델, `.env`의 `OPENAI_API_KEY`), 실제 모델 평가: 폴더 최상위에서 `python live_check.py --jobs folder_search --repeat 3`.
