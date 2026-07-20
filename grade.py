score=int(input("请输入你的成績："))

if score>=90:
    grade="A"
elif score>=80:
    grade="B"   
elif score>=70:
    grade="C"       
elif score>=60:
    grade="D"   
else:
    grade="F"


print(f"你的成績是{score}，等級是{grade}")
