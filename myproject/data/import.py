import sqlite3
import csv

conn = sqlite3.connect('D:/ВТОРАЯ_ПОПЫТКА/myproject/db.sqlite3')
cursor = conn.cursor()

with open('Пункты.csv', encoding='cp1251') as f:
    reader = csv.reader(f)
    next(reader)  # пропускаем заголовок, если он есть
    for row in reader:
        address = row[0]  # первая колонка
        cursor.execute("INSERT OR IGNORE INTO app_pickuppoints (adress) VALUES (?)", (address,))


with open('Users.csv', encoding='cp1251') as f:
    reader = csv.reader(f)
    next(reader)  # пропускаем заголовок
    
    for row in reader:
        role, fio, login, password = row
        
       
        cursor.execute("""
            INSERT OR IGNORE INTO app_users (username, fio, role, password) 
            VALUES (?, ?, ?, ?)
        """, (login, fio, role, password))

conn.commit()
conn.close()
print('✅ Данные загружены!')