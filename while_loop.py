# 從 1 數到 5
count = 1
while count <= 5:
    print(f"目前數到：{count}")
    count += 1     # 每次加 1，等同於 count = count + 1

print("數完了！")

# 一直問到使用者輸入正確的密碼為止
password = ""
while password != "python123":
    password = input("請輸入密碼：")
    if password != "python123":
        print("密碼錯誤，請再試一次")

print("密碼正確，歡迎登入！")