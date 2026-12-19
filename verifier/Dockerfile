FROM python:3.12-slim
WORKDIR /workspace
COPY verifier/ ./verifier/
COPY references/ ./references/
COPY environment/calibration.csv ./environment/calibration.csv
CMD ["python", "verifier/test_grader.py"]
