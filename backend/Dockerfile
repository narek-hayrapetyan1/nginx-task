FROM python:3.11-slim

WORKDIR /app

RUN useradd -m -s /usr/sbin/nologin appuser

COPY app.py .

RUN chown -R appuser:appuser /app

USER appuser

EXPOSE 5000

CMD ["python", "app.py"]