# 初始化任务清单
tasks = []

while True:
    print("\n任务清单管理系统")
    print("1. 添加新任务")
    print("2. 显示所有任务")
    print("3. 标记任务为已完成")
    print("4. 退出程序")

    choice = input("请输入你的选择（1-4）：")

    if choice == "1":
        task = input("请输入新任务：")
        tasks.append({"任务": task, "完成": False})
        print(f"任务 '{task}' 已添加！")

    elif choice == "2":
        if not tasks:
            print("任务清单为空！")
        else:
            print("\n任务清单：")
            for i, task in enumerate(tasks):
                status = "已完成" if task["完成"] else "未完成"
                print(f"{i + 1}. {task['任务']} - {status}")

    elif choice == "3":
        if not tasks:
            print("任务清单为空，无法标记任务！")
        else:
            print("\n任务清单：")
            for i, task in enumerate(tasks):
                status = "已完成" if task["完成"] else "未完成"
                print(f"{i + 1}. {task['任务']} - {status}")
            try:
                task_number = int(input("请输入要标记为已完成的任务编号："))
                if 1 <= task_number <= len(tasks):
                    tasks[task_number - 1]["完成"] = True
                    print(f"任务 '{tasks[task_number - 1]['任务']}' 已标记为已完成！")
                else:
                    print("输入的编号无效！")
            except ValueError:
                print("请输入有效的数字！")

    elif choice == "4":
        print("退出程序，再见！")
        break

    else:
        print("无效的选择，请输入1-4！")