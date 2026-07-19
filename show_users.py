import sqlite3

conn = sqlite3.connect('crm.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

print("📋 当前客户列表：")
for row in rows:
    print(f"ID: {row[0]}, 姓名: {row[1]}, 邮箱: {row[2]}, 公司: {row[4]}, 备注: {row[5]}")

conn.close()