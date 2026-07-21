# 找出 1 到 20 之間的偶數
print("1 到 20 之間的偶數：")
for num in range(1, 21):
    if num % 2 == 0:
        print(num, end=" ")
print()

# 九九乘法表（2~5 的）
for i in range(2, 6):
    print(f"--- {i} 的乘法表 ---")
    for j in range(1, 10):
        result = i * j
        print(f"  {i} × {j} = {result}")
    print()   # 每段之間空一行


     #計算 1 + 2 + 3 + ... + 100
total = 0
for i in range(1, 101):
    total += i

print(f"1 到 100 的總和是：{total}")
# 輸出：1 到 100 的總和是：5050