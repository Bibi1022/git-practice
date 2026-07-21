age = 25
has_id = True

# and：兩個條件都要成立
if age >= 18 and has_id:
    print("允許進場")

# or：至少一個條件成立即可
temperature = 38.5
has_cough = False
if temperature > 37.5 or has_cough:
    print("建議就醫檢查")

# not：反轉條件
is_raining = False
if not is_raining:
    print("今天不用帶傘")

# 組合使用
score = 75
attendance = 90
if score >= 60 and attendance >= 80:
    print("學期成績：及格")
elif score >= 60 or attendance >= 80:
    print("學期成績：需補考")
else:
    print("學期成績：不及格")