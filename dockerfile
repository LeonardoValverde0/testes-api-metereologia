FROM python:3.11-slim

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

CMD ["pytest"]  


## Execução 
## docker build -t clima-testes .
## docker run clima-testes