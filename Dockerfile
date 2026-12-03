FROM python:3.13-slim

WORKDIR /main

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY main.py . 
COPY home.html .
COPY  churn_model.pkl .

EXPOSE 8080

CMD ["python","main.py"]