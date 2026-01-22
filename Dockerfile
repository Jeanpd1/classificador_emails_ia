#Python
FROM python:3.12-slim

#Cria a pasta do app dentro do container
WORKDIR /app

#Copia a lista de bibliotecas
COPY requirements.txt .

#Instala as dependências
RUN pip install --no-cache-dir -r requirements.txt

#Copia todo o código
COPY . .

#Libera a porta 5000
EXPOSE 5000

#Comando para rodar o site
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
