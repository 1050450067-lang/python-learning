customer = {
    "name": "客户A",
    "monthly_budget": 3000,
    "days_since_contact": 5
}

print("客户名称：", customer["name"])
print("月预算：", customer["monthly_budget"])
print("几天没联系：", customer["days_since_contact"])

customer["monthly_budget"] = 5000
customer["city"] = "深圳"

print("修改后的预算：", customer["monthly_budget"])
print("客户城市：", customer["city"])

for key, value in customer.items():
    print(f"{key}：{value}")