from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import sqlite3
from ai_analysis import analyze_customers

app = FastAPI(title="AI-CRM 后端 API")

# ---------- 数据模型 ----------
class CustomerCreate(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    company: Optional[str] = None
    notes: Optional[str] = None

# ---------- 数据库查询辅助 ----------
def get_db_connection():
    conn = sqlite3.connect('crm.db')
    conn.row_factory = sqlite3.Row
    return conn

# ---------- API 端点 ----------

@app.get("/customers")
def list_customers():
    """返回所有客户信息，附带 AI 洞察（实时分析）"""
    customers_with_insight = analyze_customers()  # 每次调用都会重新分析，可后续优化缓存
    return {"count": len(customers_with_insight), "customers": customers_with_insight}

@app.get("/customers/{customer_id}")
def get_customer(customer_id: int):
    """获取单个客户 + AI 洞察"""
    conn = get_db_connection()
    customer = conn.execute("SELECT * FROM users WHERE id = ?", (customer_id,)).fetchone()
    conn.close()
    if customer is None:
        raise HTTPException(status_code=404, detail="客户不存在")

    # 只为这一个客户生成洞察
    insight_list = analyze_customers()
    # 简单过滤，实际可优化
    for c in insight_list:
        if c["id"] == customer_id:
            return c

    # 如果analyze_customers中没有返回（理论上不会），手动构建
    return dict(customer)

@app.post("/customers")
def create_customer(customer: CustomerCreate):
    """新增客户"""
    conn = get_db_connection()
    try:
        conn.execute(
            "INSERT INTO users (name, email, phone, company, notes) VALUES (?, ?, ?, ?, ?)",
            (customer.name, customer.email, customer.phone, customer.company, customer.notes)
        )
        conn.commit()
        new_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        return {"message": "客户创建成功", "id": new_id}
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="邮箱已存在")
    finally:
        conn.close()