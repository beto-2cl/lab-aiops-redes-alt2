FROM python:3.11-slim
RUN pip install --no-cache-dir prometheus-client
WORKDIR /app
COPY exporter.py /app/exporter.py
EXPOSE 9105
CMD ["python3", "/app/exporter.py"]
