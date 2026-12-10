study_hours = [1.5, 2, 0, 3, 2.5, 1, 4]

print("全部学习时间：", study_hours)
print("第一天：", study_hours[0])
print("最后一天：", study_hours[-1])
print("一共几天：", len(study_hours))
print("总学习时间：", sum(study_hours))
print("平均每天：", sum(study_hours) / len(study_hours))

study_hours.append(2)
print("追加一天后：", study_hours)