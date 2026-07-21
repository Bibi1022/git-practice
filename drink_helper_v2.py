def calc_total(price, quantity):
    """計算總金額"""
    return price * quantity

def get_discount(total):
    """計算折扣後金額（滿 100 打 9 折）"""
    if total >= 100:
        return int(total * 0.9)
    return total

def main():
    """主程式"""
    print("=== 飲料店點餐系統 ===")
    
    name = input("請輸入飲料名稱：")
    price = int(input("請輸入單價："))
    quantity = int(input("請輸入數量："))
    
    total = calc_total(price, quantity)
    final_total = get_discount(total)
    
    if final_total < total:
        print(f"{name} 共 {quantity} 杯")
        print(f"原價：{total} 元")
        print(f"折扣後：{final_total} 元（省 {total - final_total} 元）")
    else:
        print(f"{name} 共 {quantity} 杯，總金額 {total} 元")

if __name__ == "__main__":
    main()