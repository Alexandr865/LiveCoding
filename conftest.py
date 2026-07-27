import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

# Отключаем встроенный сетевой менеджер Selenium,
# так как мы используем системный chromedriver из Alpine
os.environ["SE_MANAGER_DISABLE"] = "true"


@pytest.fixture(scope='function', autouse=True)
def driver(request):
    options = Options()

    # Используем классический headless-режим, стабильный для Alpine
    options.add_argument('--headless')

    # Критически важные флаги для изоляции в Docker
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')  # Отключает аппаратное ускорение
    options.add_argument('--window-size=1920,1080')

    # Явно передаем путь, который подтвердил Docker
    service = Service(executable_path="/usr/bin/chromedriver")

    # Инициализируем драйвер
    driver = webdriver.Chrome(service=service, options=options)

    if request.cls is not None:
        request.cls.driver = driver

    yield driver
    driver.quit()
