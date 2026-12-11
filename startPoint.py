import importlib
import os
import subprocess
import sys


def ensure_requests() -> None:
  try:
    importlib.import_module("requests")
  except ImportError:
    print("Устанавливаю библиотеку requests...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "requests"])


ensure_requests()

import requests

# 1. Вставьте вашу Raw-ссылку сюда
url = "https://raw.githubusercontent.com/rubin3332/suprisemod/refs/heads/main/rclient.py"
filename = "downloaded_script.py"

try:
    print(f"Скачивание скрипта из {url}...")
    response = requests.get(url)
    
    # Проверяем, что файл найден (статус 200)
    if response.status_code == 200:
        # Сохраняем файл
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(response.text)
        print("Скрипт успешно скачан!")
        
        # 2. Запускаем скачанный скрипт
        print("Запуск скрипта...")
        # sys.executable гарантирует, что скрипт запустится тем же Python, что и этот код
        subprocess.run([sys.executable, filename])
        
    else:
        print(f"Ошибка при скачивании. Статус код: {response.status_code}")

finally:
    # 3. (Опционально) Удаляем временный файл после выполнения
    if os.path.exists(filename):
        os.remove(filename)
        print("Временный файл удален.")
