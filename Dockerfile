FROM python:3.12-alpine3.20

# Устанавливаем Chromium, ChromeDriver и критически важные зависимости
# ttf-freefont нужен, чтобы Chromium не зависал при попытке отрисовать текст на страницах
RUN apk update && \
    apk add --no-cache \
    chromium \
    chromium-chromedriver \
    tzdata \
    ttf-freefont \
    openjdk11-jre \
    curl \
    tar

# Установка Allure CLI (актуальная версия)
RUN curl -o allure-2.24.0.tgz -Ls https://github.com/allure-framework/allure2/releases/download/2.24.0/allure-2.24.0.tgz && \
    tar -zxvf allure-2.24.0.tgz -C /opt/ && \
    ln -s /opt/allure-2.24.0/bin/allure /usr/bin/allure && \
    rm allure-2.24.0.tgz

WORKDIR /usr/workspace

# Копируем зависимости и устанавливаем их
COPY ./requirements.txt /usr/workspace
RUN pip3 install --no-cache-dir -r requirements.txt
