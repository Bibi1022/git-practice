# range(5)：產生 0, 1, 2, 3, 4
for i in range(5):
    print(i, end=" ")
print()   # 換行
# 輸出：0 1 2 3 4

# range(1, 6)：產生 1, 2, 3, 4, 5
for i in range(1, 6):
    print(i, end=" ")
print()
# 輸出：1 2 3 4 5

# range(0, 10, 2)：產生 0, 2, 4, 6, 8
for i in range(0, 10, 2):
    print(i, end=" ")
print()
# 輸出：0 2 4 6 8

fruits = ["蘋果", "香蕉", "橘子"]

for index, fruit in enumerate(fruits):#列舉
    print(f"第 {index + 1} 個水果：{fruit}")