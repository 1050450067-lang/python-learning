import csv

total_revenue = 0

with open("sales.csv", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        quantity = int(row["quantity"])
        unit_price = float(row["unit_price"])
        amount = quantity * unit_price
        total_revenue += amount

        print(f'订单{row["order_id"]}：{amount:.2f}元')

print(f"总销售额：{total_revenue:.2f}元")