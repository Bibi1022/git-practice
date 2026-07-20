print("===飲料訂購系統===")

drink_name=input("請輸入飲料名稱：")
price=int(input("請輸入單價(元："))
quantity=int(input("請輸入數量："))

total_price=price*quantity

if total_price>100:
    discount_total=total_price*0.9
    discount_total=round(discount_total)
    print("原價",total_price,"元")
    print("滿百打九折,實付:",discount_total,"元" )
    print("現省:",total_price-discount_total,"元")


else:
    print("總金額:",total_price,"元")
    print("滿100可享9折優惠!")  