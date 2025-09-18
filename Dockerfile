# Use a imagem base do Python 3.11
FROM python:3.11-slim

# Evita problemas com buffering do Python
ENV PYTHONUNBUFFERED=1

# Instala as dependências do sistema necessárias para o Firefox e outras utilidades
RUN apt-get update && apt-get install -y \
    firefox-esr \
    wget \
    unzip \
    xvfb \
    && rm -rf /var/lib/apt/lists/*

# Instala o geckodriver
RUN wget -q https://github.com/mozilla/geckodriver/releases/download/v0.33.0/geckodriver-v0.33.0-linux64.tar.gz \
    && tar -zxf geckodriver-v0.33.0-linux64.tar.gz -C /usr/local/bin \
    && rm geckodriver-v0.33.0-linux64.tar.gz \
    && chmod +x /usr/local/bin/geckodriver

# Configura o diretório de trabalho
WORKDIR /app

# Copia os arquivos de requisitos (se existirem)
COPY requirements.txt .

# Instala as dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do código
COPY . .

# Configura o display virtual para o Selenium
ENV DISPLAY=:99

# Comando para iniciar o Xvfb e rodar o script
CMD Xvfb :99 -screen 0 1024x768x16 & python main.py