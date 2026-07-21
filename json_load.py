import json

# 用 json.load() 從 JSON 檔案讀取資料
with open("students.json", "r", encoding="utf-8") as f:
    students = json.load(f)

# 讀取後就是一般的 Python 物件，可以正常使用
print(f"共有 {len(students)} 位學生：\n")

for student in students:
    print(f"  {student['name']}，{student['age']} 歲，成績 {student['score']} 分")