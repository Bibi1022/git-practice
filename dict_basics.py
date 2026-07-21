# 建立字典——用大括號 {}，每組是 key: value，用逗號分隔
student = {
    "name": "小明",
    "age": 18,
    "grade": "A",
    "is_active": True
}

# 用「鍵」取得「值」
print(student["name"])       # 輸出：小明
print(student["age"])        # 輸出：18

# 修改值
student["age"] = 19
print(student["age"])        # 輸出：19

# 新增鍵值對
student["email"] = "ming@example.com"
print(student)