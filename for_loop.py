# 走訪 List 中的每個元素
fruits = ["蘋果", "香蕉", "橘子"]

for fruit in fruits:
    print(f"我喜歡吃{fruit}")

steps = [5320, 8450, 6030, 12010, 9800, 4300, 7600]
days = ["一", "二", "三", "四", "五", "六", "日"]

for i in range(len(steps)):
    print(f"星期{days[i]}：{steps[i]} 步")

# for 也可以走訪字串中的每個字元
for char in "Hello":
    print(char)