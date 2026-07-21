fruits = ["蘋果", "香蕉", "橘子"]
print(f"原始清單：{fruits}")

# ===== 新增元素 =====

# append()：在最後面加入一個元素
fruits.append("芒果")
print(f"append 後：{fruits}")
# 輸出：['蘋果', '香蕉', '橘子', '芒果']

# insert()：在指定位置插入一個元素
fruits.insert(1, "葡萄")
print(f"insert 後：{fruits}")
# 輸出：['蘋果', '葡萄', '香蕉', '橘子', '芒果']

# ===== 修改元素 =====

# 直接用索引修改
fruits[0] = "西瓜"
print(f"修改後：{fruits}")
# 輸出：['西瓜', '葡萄', '香蕉', '橘子', '芒果']

# ===== 刪除元素 =====

# remove()：根據值刪除（刪除第一個符合的）
fruits.remove("香蕉")
print(f"remove 後：{fruits}")
# 輸出：['西瓜', '葡萄', '橘子', '芒果']

# pop()：移除最後一個元素，並回傳它的值
removed = fruits.pop()
print(f"被移除的水果：{removed}")
print(f"pop 後：{fruits}")
# 輸出：被移除的水果：芒果
# 輸出：['西瓜', '葡萄', '橘子']
