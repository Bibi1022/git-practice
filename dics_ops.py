student = {"name": "小明", "age": 18, "grade": "A"}

# ===== 安全取值：.get() =====
# 如果 key 不存在，用 [] 會報錯，用 .get() 不會
phone = student.get("phone", "未提供")
print(f"電話：{phone}")   # 輸出：電話：未提供

# ===== 檢查 key 是否存在 =====
print("name" in student)    # 輸出：True
print("phone" in student)   # 輸出：False

# ===== 刪除鍵值對 =====
del student["grade"]
print(student)   # 輸出：{'name': '小明', 'age': 18}

# ===== 取得所有 key、value、或 key-value =====
student = {"name": "小明", "age": 18, "city": "台北"}

print(list(student.keys()))     # 輸出：['name', 'age', 'city']
print(list(student.values()))   # 輸出：['小明', 18, '台北']

student = {"name": "小明", "age": 18, "city": "台北"}

# 用 .items() 同時取得 key 和 value
for key, value in student.items():
    print(f"{key}: {value}")