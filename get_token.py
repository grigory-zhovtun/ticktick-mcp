#!/usr/bin/env python3
"""
Скрипт для получения access token от TickTick
"""
from ticktick.oauth2 import OAuth2
import os
from dotenv import load_dotenv

# Загружаем переменные окружения из .env, если файл существует
load_dotenv()

print("=" * 60)
print("Получение Access Token для TickTick MCP")
print("=" * 60)
print()

# Получаем данные из переменных окружения или запрашиваем у пользователя
client_id = os.getenv("TICKTICK_CLIENT_ID") or input("Введите Client ID: ").strip()
client_secret = os.getenv("TICKTICK_CLIENT_SECRET") or input("Введите Client Secret: ").strip()
redirect_uri = os.getenv("TICKTICK_REDIRECT_URI") or "http://127.0.0.1:8080"

print()
print(f"Client ID: {client_id}")
print(f"Redirect URI: {redirect_uri}")
print()
print("Открываю браузер для авторизации...")
print("После авторизации токен будет сохранен в файл .token-oauth")
print()

try:
    auth_client = OAuth2(
        client_id=client_id,
        client_secret=client_secret,
        redirect_uri=redirect_uri
    )
    
    # Получаем access token (откроется браузер)
    auth_client.get_access_token()
    
    # Получаем токен
    access_token = auth_client.token_info.get("access_token")
    
    if access_token:
        print()
        print("=" * 60)
        print("УСПЕХ! Access Token получен:")
        print("=" * 60)
        print(access_token)
        print()
        print("Добавьте этот токен в файл .env:")
        print(f"TICKTICK_API_KEY={access_token}")
        print()
        
        # Предлагаем сохранить в .env
        save = input("Сохранить токен в .env файл? (y/n): ").strip().lower()
        if save == 'y':
            env_content = f"TICKTICK_API_KEY={access_token}\n"
            if os.path.exists(".env"):
                with open(".env", "r") as f:
                    existing = f.read()
                if "TICKTICK_API_KEY" not in existing:
                    with open(".env", "a") as f:
                        f.write(env_content)
                    print("Токен добавлен в .env")
                else:
                    print("TICKTICK_API_KEY уже существует в .env. Обновите его вручную.")
            else:
                with open(".env", "w") as f:
                    f.write(env_content)
                print("Токен сохранен в .env")
    else:
        print("Ошибка: не удалось получить access token")
        
except Exception as e:
    print(f"Ошибка: {e}")
    print()
    print("Убедитесь, что:")
    print("1. Вы зарегистрировали приложение на https://developer.ticktick.com/")
    print("2. Client ID и Client Secret правильные")
    print("3. Redirect URI совпадает с указанным в настройках приложения")

