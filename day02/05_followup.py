customers = [
    {"name": "客户A", "days_since_contact": 2},
    {"name": "客户B", "days_since_contact": 9},
    {"name": "客户C", "days_since_contact": 20}
]

for customer in customers:
    name = customer["name"]
    days = customer["days_since_contact"]

    if days >= 14:
        priority = "高"
    elif days >= 7:
        priority = "中"
    else:
        priority = "低"

    print(f"{name}：{priority}优先级")