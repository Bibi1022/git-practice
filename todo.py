import json
import os

TODO_FILE = "todo.json"


def load_todos():
    """從 JSON 檔案載入待辦事項"""
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_todos(todos):
    """儲存待辦事項到 JSON 檔案"""
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


def add_todo(task):
    """新增待辦事項"""
    todos = load_todos()
    todos.append({"task": task, "done": False})
    save_todos(todos)
    print(f"✅ 已新增待辦事項：{task}")


def list_todos():
    """查看所有待辦事項"""
    todos = load_todos()
    if not todos:
        print("📋 目前沒有任何待辦事項")
        return
    
    print("\n📋 待辦事項列表：")
    print("-" * 40)
    for i, todo in enumerate(todos, 1):
        status = "✔" if todo["done"] else "✗"
        print(f"{i}. [{status}] {todo['task']}")
    print("-" * 40)


def mark_done(index):
    """標記某項為已完成"""
    todos = load_todos()
    if 1 <= index <= len(todos):
        todos[index - 1]["done"] = True
        save_todos(todos)
        print(f"🎉 已完成：{todos[index - 1]['task']}")
    else:
        print(f"❌ 無效的編號：{index}")


def main():
    """主程式選單"""
    while True:
        print("\n===== 待辦事項管理程式 =====")
        print("1. 新增待辦事項")
        print("2. 查看所有待辦事項")
        print("3. 標記為已完成")
        print("4. 離開")
        print("=" * 28)
        
        choice = input("請選擇功能 (1-4)：")
        
        if choice == "1":
            task = input("請輸入待辦事項：")
            if task.strip():
                add_todo(task)
            else:
                print("❌ 待辦事項不可為空")
        elif choice == "2":
            list_todos()
        elif choice == "3":
            list_todos()
            try:
                index = int(input("請輸入要標記完成的編號："))
                mark_done(index)
            except ValueError:
                print("❌ 請輸入有效的數字")
        elif choice == "4":
            print("👋 再見！")
            break
        else:
            print("❌ 無效的選項，請重新選擇")

# 執行主程式
if __name__ == "__main__":
    main()