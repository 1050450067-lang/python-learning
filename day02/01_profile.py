name = input("请输入你的名字：")
age = int(input("请输入你的年龄："))
monthly_saving = float(input("你每月能存多少钱："))

yearly_saving = monthly_saving * 12
five_year_saving = yearly_saving * 5

print(f"你好，{name}")
print(f"你今年{age}岁")
print(f"你每月存{monthly_saving:.2f}元")
print(f"一年可以存{yearly_saving:.2f}元")
print(f"五年可以存{five_year_saving:.2f}元")
