scores = []

print("請輸入 5 位學生的成績：")
for i in range(1, 6):
    score = int(input(f"第 {i} 位學生的成績："))
    scores.append(score)

average = sum(scores) / len(scores)
print(f"\n=== 成績統計 ===")
print(f"所有成績：{scores}")
print(f"平均分數：{average:.1f}")
print(f"最高分：{max(scores)}")
print(f"最低分：{min(scores)}")