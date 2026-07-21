import json

students = [
    {"name": "小明", "age": 18, "score": 85},
    {"name": "小華", "age": 17, "score": 92},
    {"name": "小美", "age": 18, "score": 78},
]

# 用 json.dump() 將資料寫入 JSON 檔案
with open("students.json", "w", encoding="utf-8") as f:
    json.dump(students, f, ensure_ascii=False, indent=2)

print("學生資料已儲存到 students.json")