import json


def load_records(filename):
    """從 JSON 檔案載入記帳記錄"""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []   # 如果檔案不存在，回傳空清單


def save_records(filename, records):
    """將記帳記錄存入 JSON 檔案"""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


def add_record(records):
    """新增一筆支出記錄"""
    item = input("品項：")
    amount = int(input("金額："))
    record = {"item": item, "amount": amount}
    records.append(record)
    print(f"已新增：{item} ${amount}")


def show_records(records):
    """顯示所有支出記錄"""
    if len(records) == 0:
        print("目前沒有任何記錄")
        return

    print("\n=== 支出記錄 ===")
    total = 0
    for i, record in enumerate(records, 1):
        print(f"  {i}. {record['item']}：${record['amount']}")
        total += record["amount"]
    print(f"  --- 總計：${total} ---\n")


def main():
    """主程式"""
    filename = "expense.json"
    records = load_records(filename)

    print("=== 簡易記帳程式 ===")

    while True:
        print("1. 新增支出")
        print("2. 查看所有支出")
        print("3. 離開")
        choice = input("請選擇功能（1/2/3）：")

        if choice == "1":
            add_record(records)
            save_records(filename, records)
        elif choice == "2":
            show_records(records)
        elif choice == "3":
            print("再見！")
            break
        else:
            print("無效的選擇，請重新輸入\n")


if __name__ == "__main__":
    main()