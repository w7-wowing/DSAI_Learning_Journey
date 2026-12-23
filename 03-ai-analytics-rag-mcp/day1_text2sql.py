# 直接复用课程 Notebook 里自带的 get_completion 函数
def get_completion(prompt, model= "gpt-4o-mini"):
    messages = [{"role": "user", "content": prompt}]
    response = openai.ChatCompletion.create(
        model=model,
        messages=messages,
        temperature=0, # this is the degree of randomness of the model's output
    )
    return response.choices[0].message["content"]

# 假设我们有一张电商订单表，先告诉大模型表结构（Schema）
table_schema = """
Table: orders
Columns:
- order_id (INT)
- product_name (VARCHAR)
- category (VARCHAR)
- quantity (INT)
- price (DECIMAL)
- order_date (DATE)
"""

# 用户的自然语言提问
user_question = "帮我查一下上个月总销售额最高的前 3 个产品，按销售额从高到低排序。"

# 运用课程里的 Prompt 技巧：明确角色 + 分隔符 + 限制输出格式
prompt = f"""
You are an expert Data Analyst specializing in MySQL.
Based on the database schema delimited by triple backticks, write a valid MySQL query to answer the user's question.

Database Schema:
```{table_schema}```

User Question:
```{user_question}```

Requirements:
1. Output ONLY a JSON object with two keys: "sql_query" and "explanation".
2. Do not include markdown formatting like ```json.
3. If the schema lacks required columns, set sql_query to null and explain why.
"""

response = get_completion(prompt)
print(response)
