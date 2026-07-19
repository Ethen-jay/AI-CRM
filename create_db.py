import sqlite3

# 连接数据库（文件不存在会自动创建）
conn = sqlite3.connect('crm.db')
cursor = conn.cursor()

# 创建用户表
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        phone TEXT,
        company TEXT,
        notes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
''')

# 提交更改并关闭连接
conn.commit()
conn.close()

print("✅ 数据库 crm.db 和 users 表已创建！")