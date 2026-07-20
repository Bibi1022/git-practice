height_cm=float(input("請輸入你的身高(公分)："))
weight_kg=float(input("請輸入你的體重(公斤)："))

height_m=height_cm/100
bmi=weight_kg/(height_m**2)

print(f"你的BMI值為{bmi:.1f}")  