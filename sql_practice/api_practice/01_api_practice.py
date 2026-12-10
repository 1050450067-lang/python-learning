import requests

url = "https://jsonplaceholder.typicode.com/todos?userId=1"

response = requests.get(url, timeout=10)

print("状态码：", response.status_code)

tasks = response.json()

print("数据类型：", type(tasks))
print("任务数量：", len(tasks))

for task in tasks[:5]:
    print(
        task["id"],
        task["title"],
        task["completed"]
    )