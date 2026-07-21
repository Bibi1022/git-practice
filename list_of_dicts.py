students = [
    {"name": "小明", "score": 85},
    {"name": "小華", "score": 92},
    {"name": "小美", "score": 78},
]

# 走訪每位學生
for student in students:
    print(f"{student['name']}：{student['score']} 分")

# 計算平均分數
total = 0
for student in students:
    total += student["score"]
average = total / len(students)

print(f"\n班級平均分數：{average:.1f} 分")


member = {
    "phone": "0912-345-678",
    "name": "小明",
    "points": 120
}

print(member["name"])    # 小明
print(member["points"])  # 120