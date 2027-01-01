import json
import os

DATA_FILE = "grades.json"


def load_data():
    """从 JSON 文件读取学生成绩数据。"""
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save_data(students):
    """将学生成绩数据保存到 JSON 文件。"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=2)


def add_student(students):
    """录入一名学生的成绩。"""
    student_id = input("请输入学号：").strip()
    name = input("请输入姓名：").strip()

    if not student_id or not name:
        print("学号和姓名不能为空。")
        return

    if any(item["id"] == student_id for item in students):
        print("该学号已经存在。")
        return

    try:
        score = float(input("请输入成绩：").strip())
    except ValueError:
        print("成绩必须是数字。")
        return

    if score < 0 or score > 100:
        print("成绩应在 0 到 100 之间。")
        return

    students.append({
        "id": student_id,
        "name": name,
        "score": score
    })
    save_data(students)
    print("学生成绩录入成功。")


def list_students(students):
    """显示全部学生成绩。"""
    if not students:
        print("当前没有学生成绩数据。")
        return

    print("\n学号\t姓名\t成绩")
    print("-" * 30)
    for item in students:
        print(f"{item['id']}\t{item['name']}\t{item['score']}")


def calculate_average(students):
    """计算全部学生的平均分。"""
    if not students:
        print("当前没有学生成绩数据，无法计算平均分。")
        return

    average = sum(item["score"] for item in students) / len(students)
    print(f"共有 {len(students)} 名学生，平均分为：{average:.2f}")


def delete_student(students):
    """根据学号删除学生成绩。"""
    student_id = input("请输入要删除的学号：").strip()

    for index, item in enumerate(students):
        if item["id"] == student_id:
            students.pop(index)
            save_data(students)
            print("删除成功。")
            return

    print("未找到该学号。")


def show_menu():
    """显示功能菜单。"""
    print("\n===== 学生成绩管理系统 =====")
    print("1. 录入学生成绩")
    print("2. 查看全部成绩")
    print("3. 计算平均分")
    print("4. 删除学生成绩")
    print("5. 退出系统")


def main():
    students = load_data()

    while True:
        show_menu()
        choice = input("请输入功能编号：").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            list_students(students)
        elif choice == "3":
            calculate_average(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            print("已退出系统。")
            break
        else:
            print("输入的编号无效，请重新输入。")


if __name__ == "__main__":
    main()
