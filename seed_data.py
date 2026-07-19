import sqlite3

conn = sqlite3.connect('crm.db')
cursor = conn.cursor()

# 准备 5 条模拟数据
users = [
    ("张三", "zhangsan@example.com", "13800001111", "阿里云", "潜在客户，需跟进"),
    ("李花", "lihua@example.com", "13900002222", "腾讯云", "已签约 VIP"),
    ("王五", "wangwu@test.cn", "13600003333", "华为云", "待激活试用"),
    ("赵六", "zhaoliu@demo.com", "13700004444", "百度云", "流失预警"),
    ("钱七", "qianqi@sample.org", "13500005555", "京东云", "新注册用户"),
]

cursor.executemany(
    "INSERT INTO users (name, email, phone, company, notes) VALUES (?, ?, ?, ?, ?)",
    users
)

conn.commit()
conn.close()

print(f"✅ 成功插入 {len(users)} 条模拟客户数据！")