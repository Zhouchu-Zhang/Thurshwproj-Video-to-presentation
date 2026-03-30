FROM python:3.10

WORKDIR /app

COPY api_main.py /app
COPY requirements.txt /app

RUN pip install -r requirements.txt

EXPOSE 8000

CMD ["uvicorn", "api_main:app", "--host", "0.0.0.0", "--port", "8000"]