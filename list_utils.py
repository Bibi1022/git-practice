numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# ===== in 運算子：檢查元素是否在 List 中 =====
print(3 in numbers)     # 輸出：True
print(99 in numbers)    # 輸出：False

# ===== sorted()：排序（不改變原 List，回傳新的 List）=====
sorted_numbers = sorted(numbers)
print(f"排序後：{sorted_numbers}")    # 輸出：[1, 1, 2, 3, 4, 5, 6, 9]
print(f"原 List：{numbers}")          # 輸出：[3, 1, 4, 1, 5, 9, 2, 6]（沒變）

# ===== 常用內建函式 =====
print(f"長度：{len(numbers)}")    # 輸出：長度：8
print(f"總和：{sum(numbers)}")    # 輸出：總和：31
print(f"最小值：{min(numbers)}")  # 輸出：最小值：1
print(f"最大值：{max(numbers)}")  # 輸出：最大值：9