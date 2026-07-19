import os
import sqlite3
import json
import requests
from dotenv import load_dotenv

load_dotenv()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"

def analyze_customers():
    conn = sqlite3.connect('crm.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    customers = cursor.fetchall()
    conn.close()

    results = []
    for customer in customers:
        prompt = f"""
        你是一个客户关系管理专家。请根据以下客户信息，给出简洁的AI洞察（价值评级、流失风险、跟进建议）。
        客户信息：
        姓名：{customer['name']}
        公司：{customer['company'] or '无'}
        备注：{customer['notes'] or '无'}
        邮箱：{customer['email']}
        请用中文回答，限制在100字以内。
        """

        headers = {
            "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
            "Content-Type": "application/json"
        }
        data = {
            "model": "deepseek-chat",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 150,
            "temperature": 0.7
        }

        try:
            response = requests.post(DEEPSEEK_API_URL, headers=headers, json=data)
            if response.status_code == 200:
                reply = response.json()['choices'][0]['message']['content'].strip()
            else:
                reply = f"API错误: {response.status_code}"
        except Exception as e:
            reply = f"请求异常: {str(e)}"

        results.append({
            "id": customer['id'],
            "name": customer['name'],
            "email": customer['email'],
            "phone": customer['phone'],
            "company": customer['company'],
            "notes": customer['notes'],
            "created_at": customer['created_at'],
            "ai_insight": reply
        })

    return results

# 保留独立运行的支持（可选）
if __name__ == "__main__":
    results = analyze_customers()
    print(f"📊 共分析 {len(results)} 位客户")
    for r in results:
        print(f"👤 {r['name']} ({r['company']}): {r['ai_insight'][:50]}...")
    print("✅ 分析完成")