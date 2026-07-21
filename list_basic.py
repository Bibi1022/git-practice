# 建立 List——用中括號 []，元素之間用逗號分隔
fruits = ["蘋果", "香蕉", "橘子"]
numbers = [1, 2, 3, 4, 5]
mixed = ["Hello", 42, 3.14, True]   # List 可以混合不同型態

# 印出整個 List
print(fruits)        # 輸出：['蘋果', '香蕉', '橘子']
print(len(fruits))   # 輸出：3（List 中有 3 個元素）

# 用索引取得元素（跟字串一樣，從 0 開始）
print(fruits[0])     # 輸出：蘋果（第 1 個）
print(fruits[1])     # 輸出：香蕉（第 2 個）
print(fruits[-1])    # 輸出：橘子（最後一個）

# List 也可以做切片
print(numbers[1:4])  # 輸出：[2, 3, 4]

# 建立空的 List（之後再慢慢加入元素）
empty_list = []
print(empty_list)        # 輸出：[]
print(len(empty_list))   # 輸出：0