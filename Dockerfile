FROM python:3.11-slim

WORKDIR /app

COPY index.html .
COPY serve.py .
COPY package.json .

RUN mkdir -p themes

EXPOSE 8000

CMD ["python", "serve.py"]
