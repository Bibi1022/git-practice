# 實用範例：處理使用者輸入的 Email
email = "  User@Example.COM  "

# 去除前後空白，再轉小寫
clean_email = email.strip().lower()
print(clean_email)   # 輸出：user@example.com

# 檢查是否包含 @
has_at = "@" in clean_email
print(f"包含 @：{has_at}")   # 輸出：包含 @：True

# 用 @ 分割 email
parts = clean_email.split("@")
print(f"使用者名稱：{parts[0]}")   # 輸出：使用者名稱：user
print(f"網域名稱：{parts[1]}")     # 輸出：網域名稱：example.com

# split() 和 join() 是一對相反的操作
sentence = "Python 是一種 程式語言"

# split() 把字串切成 List
words = sentence.split(" ")
print(words)   # 輸出：['Python', '是一種', '程式語言']

# join() 把 List 合併回字串
result = "-".join(words)
print(result)  # 輸出：Python-是一種-程式語言