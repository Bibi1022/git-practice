def calc_total(price, quantity):
    """計算總金額"""
    return price * quantity

name = input("請輸入飲料名稱：")
price = int(input("請輸入單價："))
quantity = int(input("請輸入數量："))

total = calc_total(price, quantity)
print(f"{name} 共 {quantity} 杯，總金額 {total} 元")