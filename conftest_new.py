import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

# Проверяем, запущен ли код внутри Docker-контейнера
IS_IN_DOCKER = os.path.exists('/dockerenv') or os.path.exists('/.dockerenv')

if IS_IN_DOCKER:
    os.environ["SE_MANAGER_DISABLE"] = "true"


@pytest.fixture(scope='function', autouse=True)
def driver(request):
    options = Options()

    if IS_IN_DOCKER:
        # Настройки строго для Docker (Headless)
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')

        service = Service(executable_path="/usr/bin/chromedriver")
        driver = webdriver.Chrome(service=service, options=options)
    else:
        # Настройки для локального запуска на Astra Linux (С ЭКРАНОМ)
        options.add_argument('--window-size=1920,1080')

        # КРИТИЧЕСКИ ВАЖНО ДЛЯ ASTRA LINUX:
        # Без этих флагов локальная система безопасности убивает процесс Chrome при старте
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')

        # Явно укажем системный путь к драйверу Astra Linux, если автопоиск сбоит в Python 3.7
        # Обычно в Astra он лежит тут: /usr/lib/chromium-browser/chromedriver
        if os.path.exists("/usr/lib/chromium-browser/chromedriver"):
            service = Service(executable_path="/usr/lib/chromium-browser/chromedriver")
            driver = webdriver.Chrome(service=service, options=options)
        else:
            # Если системного драйвера нет, пусть менеджер пробует сам с новыми флагами
            driver = webdriver.Chrome(options=options)

    if request.cls is not None:
        request.cls.driver = driver

    yield driver
    driver.quit()
