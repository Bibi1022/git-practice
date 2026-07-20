price=35
quantity=7

free_count=quantity//3
paid_count=quantity-free_count

original_price=price*quantity
actual_total=price*paid_count
saved=original_price-actual_total

print("單價:",price,"元")
print("購買數量:",quantity,"個")
print("免費數量:",free_count,"個")
print("原價總計:",original_price,"元")
print("實付金額:",actual_total,"元")
print("省錢:",saved,"元")