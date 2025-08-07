FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY earthquake_sentinel/ ./earthquake_sentinel/
CMD ["uvicorn", "earthquake_sentinel.server:app", "--host", "0.0.0.0", "--port", "8000"]
