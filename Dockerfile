from python:3.13-slim

workdir /main

copy requirements.txt .

run pip install --no-cache-dir -r requirements.txt

copy main.py . 
copy  churn_model.pkl .

expose 8080

CMD ["python","main.py"]