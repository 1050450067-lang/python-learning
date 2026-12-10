with open("note.txt", "w", encoding="utf-8") as file:
    file.write("第一天：学习文件读写\n")
    file.write("第二天：处理CSV\n")

with open("note.txt", "a", encoding="utf-8") as file:
    file.write("第三天：筛选订单\n")

with open("note.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)