scores = []

print("請輸入 5 位選手的成績：")
scores.append(int(input("第 1 位成績：")))
scores.append(int(input("第 2 位成績：")))
scores.append(int(input("第 3 位成績：")))
scores.append(int(input("第 4 位成績：")))
scores.append(int(input("第 5 位成績：")))

first_place = max(scores)
last_place = min(scores)

print(f"\n第 1 名成績：{first_place}")
print(f"最後 1 名成績：{last_place}")