import json

# Python 字典
student = {
    "name": "小明",
    "age": 18,
    "scores": [85, 92, 78]
}

# 用 json.dumps() 將 Python 物件轉成 JSON 字串
json_string = json.dumps(student, ensure_ascii=False, indent=2)
print("JSON 格式：")
print(json_string)