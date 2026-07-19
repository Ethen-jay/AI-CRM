import os
from dotenv import load_dotenv
from openai import OpenAI

# 读取 .env 里的环境变量
load_dotenv()

# 初始化 DeepSeek 的客户端
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL")
)

# 发送第一条消息
response = client.chat.completions.create(
    model="deepseek-chat",          # 模型名称
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "你好！请和我打个招呼，并告诉我你可以做什么？"}
    ],
    temperature=0.7,
    max_tokens=100
)

# 打印 AI 回复
print("🤖 AI 回复：")
print(response.choices[0].message.content)