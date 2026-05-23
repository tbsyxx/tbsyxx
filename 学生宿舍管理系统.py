# 使用列表存储所有学生信息，每个学生是一个字典
students_list = []

def print_menu():
    #显示系统主菜单
    print("学生宿舍管理系统 (管理员版)")
    print("1.录入新学生信息")
    print("2.按学号查找学生")
    print("3.按宿舍号查找学生")
    print("4.显示所有学生信息")
    print("0.退出系统")


def add_student():
    #1.录入新学生信息
    print("\n录入学生信息")
    sid = input("请输入学号: ")

    #去重检查：确保学号唯一
    for stu in students_list:
        if stu['sid'] == sid:
            print("该学号已存在！")
            return

    name = input("请输入姓名: ")
    gender = input("请输入性别 (男/女): ")
    room = input("请输入宿舍房间号: ")
    phone = input("请输入联系电话: ")

    #将信息打包成字典
    new_student = {
        'sid': sid,
        'name': name,
        'gender': gender,
        'room': room,
        'phone': phone
    }

    #添加到全局列表
    students_list.append(new_student)
    print(f"成功录入：{name} 的信息！")


def search_by_sid():
    #2.按学号查找学生信息
    print("\n按学号查询")
    sid = input("请输入要查找的学号: ")

    found = False
    for stu in students_list:
        if stu['sid'] == sid:
            print("\n查询结果：")
            print(
                f"学号: {stu['sid']} | 姓名: {stu['name']} | 性别: {stu['gender']} | 宿舍: {stu['room']} | 电话: {stu['phone']}")
            found = True
            break

    if not found:
        print("未找到该学号的学生。")


def search_by_room():
    #3.按宿舍号查找该宿舍所有学生
    print("\n按宿舍号查询")
    room_id = input("请输入要查询的宿舍号: ")

    results = []
    for stu in students_list:
        if stu['room'] == room_id:
            results.append(stu)

    if results:
        print(f"\n宿舍 {room_id} 的学生名单如下：")
        for s in results:
            print(f"姓名: {s['name']} ({s['sid']}) | 性别: {s['gender']} | 电话: {s['phone']}")
    else:
        print(f"宿舍 {room_id} 目前没有登记学生。")


def show_all():
    #4.显示所有学生信息
    print("\n所有学生列表")
    if not students_list:
        print("当前系统内无数据。")
        return

    #打印表头
    print(f"{'学号':<10} {'姓名':<10} {'性别':<5} {'宿舍号':<10} {'联系电话':<15}")

    for stu in students_list:
        print(f"{stu['sid']:<10} {stu['name']:<10} {stu['gender']:<5} {stu['room']:<10} {stu['phone']:<15}")


def main():
    #主程序逻辑控制
    while True:
        #1.打印菜单
        print_menu()

        #2.获取用户选择
        choice = input("请输入需要进行的操作序号: ")

        #3.根据选择调用函数
        if choice == '1':
            add_student()
        elif choice == '2':
            search_by_sid()
        elif choice == '3':
            search_by_room()
        elif choice == '4':
            show_all()
        elif choice == '0':
            print("感谢使用，再见！")
            break
        else:
            print("输入有误，请重新输入。")

main()