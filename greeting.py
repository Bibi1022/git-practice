def greet(name):
    """打招呼函式"""
    return f"你好，{name}！"

def farewell(name):
    """道別函式"""
    return f"再見，{name}！"

# 只有直接執行這個檔案時，才會執行以下程式碼
if __name__ == "__main__":
    print("=== 測試 greetings 模組 ===")
    print(greet("小明"))
    print(farewell("小華"))