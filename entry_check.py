mask_input = input("是否有戴口罩（y/n）：")
id_input = input("是否有學生證（y/n）：")

# 把使用者輸入的 y/n 轉換成布林值
has_mask = mask_input == "y"
has_id = id_input == "y"

if has_mask and has_id:
    print("允許進場")
else:
    print("無法進場")