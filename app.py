import json
import getpass
import psycopg2
from psycopg2 import Error

def main():
    with open('config.json', 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    print("Подключение к PostgreSQL")
    username = input("Введите логин: ")
    password = getpass.getpass("Введите пароль: ")
    
    connection_params = {
        'host': config.get('host'),
        'port': config.get('port'),
        'database': config.get('database', ''),
        'user': username,
        'password': password,
        'sslmode': config.get('sslmode', 'prefer'),
        'options': config.get('options', '')
    }
    
    connection = None
    try:
        connection = psycopg2.connect(**connection_params)
        cursor = connection.cursor()
        
        cursor.execute("SELECT version();")
        result = cursor.fetchone()
        print(result[0])
        
        cursor.close()
        
    except (Exception, Error) as error:
        print("Ошибка при работе:", error)
        
    finally:
        if connection:
            connection.close()

if __name__ == "__main__":
    main()
