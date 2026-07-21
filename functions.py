# 用 def 定義函式
def greet(name):
    print(f"你好，{name}！歡迎來到 Python 的世界！")

# 呼叫函式（使用函式）
greet("小明")
greet("小華")
greet("小美")

def calculate_bmi(height_cm, weight_kg):
    """計算 BMI"""
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 1)

# 呼叫函式並用變數接住回傳值
my_bmi = calculate_bmi(160, 65)
print(f"我的 BMI：{my_bmi}")

friend_bmi = calculate_bmi(165, 55)
print(f"朋友的 BMI：{friend_bmi}")

def greet(name, greeting="你好"):
    print(f"{greeting}，{name}！")

greet("小明")               # 輸出：你好，小明！（使用預設值）
greet("小明", "哈囉")       # 輸出：哈囉，小明！（自己指定）
greet("小明", "早安")       # 輸出：早安，小明！

def analyze_scores(scores):
    """分析成績，回傳最高分、最低分和平均"""
    highest = max(scores)
    lowest = min(scores)
    average = sum(scores) / len(scores)
    return highest, lowest, average

scores = [85, 92, 78, 95, 88]

# 用多個變數接住多個回傳值
high, low, avg = analyze_scores(scores)
print(f"最高分：{high}")
print(f"最低分：{low}")
print(f"平均分：{avg:.1f}")

def calculate_area(width, height):
    """計算長方形的面積。

    參數：
        width: 寬度
        height: 高度

    回傳：
        面積（寬 × 高）
    """
    return width * height
area = calculate_area(3,7)
print(f"長方形的面積：{area}")