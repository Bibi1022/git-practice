count = 0

while True:
    item = input("請輸入品項（輸入 no 結束）：")
    if item == "no":
        break
    count += 1
    print(f"已加入：{item}")

print(f"總共點了 {count} 項")

# break 範例：讓使用者輸入 quit 時離開
while True:
    command = input("請輸入指令（輸入 quit 離開）：")
    if command == "quit":
        print("再見！")
        break
    print(f"你輸入了：{command}")

# continue 範例：跳過偶數，只印奇數
count = 0
while count < 10:
    count += 1
    if count % 2 == 0:   # 如果是偶數
        continue          # 跳過，不執行下面的 print
    print(count)          # 只有奇數會被印出1
    