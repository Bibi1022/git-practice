total = int(input("請輸入訂單金額："))

if total >= 300:
    shipping = 0
elif total >= 200:
    shipping = 30
else:
    shipping = 60

print(f"運費：{shipping} 元")
print(f"結帳金額：{total + shipping} 元")