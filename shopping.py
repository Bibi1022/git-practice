shopping_list = []

shopping_list.append(input("請輸入第 1 樣食材："))
shopping_list.append(input("請輸入第 2 樣食材："))
shopping_list.append(input("請輸入第 3 樣食材："))

print(f"\n你的採買清單（共 {len(shopping_list)} 項）：")
for i in range(len(shopping_list)):
    print(f"  {i + 1}. {shopping_list[i]}")