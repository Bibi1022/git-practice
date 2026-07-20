age=int(input("请输入你的年龄：")  )
if age>=18:
    print("你已经成年了")
   
else:
    print("你还未成年")
    years_left=18-age
    print(f"你还需要{years_left}年才能成年")