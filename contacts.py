def create_contact(name, phone, email="未提供"):
    """建立一個聯絡人字典"""
    return {
        "name": name,
        "phone": phone,
        "email": email
    }

def print_contact(contact):
    """印出聯絡人資訊"""
    print(f"  姓名：{contact['name']}")
    print(f"  電話：{contact['phone']}")
    print(f"  Email：{contact['email']}")
    print("-" * 30)

def find_contact(contacts, name):
    """根據姓名搜尋聯絡人"""
    for contact in contacts:
        if contact["name"] == name:
            return contact
    return None

# 建立通訊錄
contacts = [
    create_contact("小明", "0912-345-678", "ming@example.com"),
    create_contact("小華", "0923-456-789"),
    create_contact("小美", "0934-567-890", "mei@example.com"),
]

# 顯示所有聯絡人
print("=== 通訊錄 ===")
for contact in contacts:
    print_contact(contact)

# 搜尋功能
search_name = input("請輸入要搜尋的姓名：")
result = find_contact(contacts, search_name)

if result is not None:
    print(f"\n找到了！")
    print_contact(result)
else:
    print(f"\n找不到「{search_name}」")