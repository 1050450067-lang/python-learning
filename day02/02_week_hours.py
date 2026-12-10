total_hours = 0

for day in range(1, 8):
    hours = float(input(f"第{day}天学习了多少小时："))
    total_hours += hours

    if hours >= 2:
        print("今天达标")
    else:
        print("今天未达标")

average_hours = total_hours / 7

print(f"本周总学习时间：{total_hours:.2f}小时")
print(f"平均每天：{average_hours:.2f}小时")