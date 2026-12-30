FROM python:3.13-slim
LABEL org.opencontainers.image.source=https://github.com/thelordofexcellence/visitor_count
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 8000
CMD ["python", "-u", "app.py"]