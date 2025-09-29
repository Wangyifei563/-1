# 提示用户输入分数
score = int(input("请输入一个分数（0-100）："))

# 根据分数判断等级
if 90 <= score <= 100:
    print("优秀")
elif 75 <= score < 90:
    print("良好")
elif 60 <= score < 75:
    print("及格")
elif 0 <= score < 60:
    print("不及格")
else:
    print("输入有误，请输入0-100之间的分数！")