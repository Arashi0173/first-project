name = input("你叫什么名字？")
print (f"你好，{name}!")
for i in range(1,4):
    print(f"这是第{i}次运行")
hour = int(input("今天想学几个小时？"))
week_hours = hour * 7
print(f"好的，{name}！你今天想学{hour}个小时，一周就是{week_hours}个小时。")