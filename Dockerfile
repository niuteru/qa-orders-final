FROM python:3.13-slim

WORKDIR /app

COPY orders.py . 

CMD ["python", "orders.py"]
