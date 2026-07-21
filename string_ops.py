# 字串可以用雙引號或單引號
greeting = "Hello"
name = '小明'

# 字串串接（用 + 把兩段文字黏在一起）
message = greeting + ", " + name + "!"
print(message)   # 輸出：Hello, 小明!

# 字串重複（用 * 重複文字）
line = "=" * 30
print(line)      # 輸出：==============================

# 字串長度（用 len() 計算字元數）
print(len("Hello"))      # 輸出：5
print(len("你好世界"))    # 輸出：4（每個中文字算 1 個字元）
# 換行
print("第一行\n第二行\n第三行")

# Tab 縮排（對齊用）
print("姓名\t年齡\t城市")
print("小明\t25\t台北")
print("小華\t30\t高雄")