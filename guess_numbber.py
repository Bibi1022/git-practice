import random

answer = random.randint(1, 100)
attempts = 0

print("=== 猜數字遊戲 ===")
print("我心裡想了一個 1 到 100 之間的數字，猜猜看！",answer)

while True:
    guess = int(input("你的猜測："))
    attempts += 1

    if guess < answer:
        print("太小了！再猜大一點")
    elif guess > answer:
        print("太大了！再猜小一點")
    else:
        print(f"恭喜你猜對了！答案就是 {answer}")
        print(f"你總共猜了 {attempts} 次")
        break