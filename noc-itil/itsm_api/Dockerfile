FROM python:3.11-slim
RUN pip install --no-cache-dir fastapi uvicorn pydantic
WORKDIR /app
COPY app.py /app/app.py
EXPOSE 8080
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]
