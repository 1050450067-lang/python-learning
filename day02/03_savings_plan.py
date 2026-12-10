def calculate_yearly_saving(monthly_saving):
    return monthly_saving * 12


def project_savings(initial_money, monthly_saving, years=5):
    balance = initial_money

    for year in range(1, years + 1):
        yearly_saving = calculate_yearly_saving(monthly_saving)
        balance = balance + yearly_saving
        print(f"第{year}年末：{balance:.2f}元")

    return balance


initial_money = float(input("当前存款："))
monthly_saving = float(input("每月能存多少钱："))

final_balance = project_savings(initial_money, monthly_saving)

print(f"五年后的存款：{final_balance:.2f}元")