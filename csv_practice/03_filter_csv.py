import csv

input_file = "sales.csv"
output_file = "high_value_orders.csv"

fieldnames = [
    "order_id",
    "date",
    "customer",
    "product",
    "quantity",
    "unit_price",
    "city",
    "amount"
]

with open(input_file, "r", encoding="utf-8-sig", newline="") as source_file:
    reader = csv.DictReader(source_file)

    with open(output_file, "w", encoding="utf-8-sig", newline="") as target_file:
        writer = csv.DictWriter(target_file, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            amount = int(row["quantity"]) * float(row["unit_price"])

            if amount >= 500:
                row["amount"] = f"{amount:.2f}"
                writer.writerow(row)
                print(f'订单{row["order_id"]}已写入')

print("筛选完成")