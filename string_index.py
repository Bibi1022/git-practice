text = "Python"

# 取得單一字元（用 [索引] ）
print(text[0])     # 輸出：P（第 1 個字元，索引是 0）
print(text[1])     # 輸出：y（第 2 個字元，索引是 1）
print(text[5])     # 輸出：n（第 6 個字元，索引是 5）
print(text[-1])    # 輸出：n（最後一個字元）
print(text[-2])    # 輸出：o（倒數第二個字元）

# 切片：[開始:結束]（不包含結束位置）
print(text[0:3])   # 輸出：Pyt（索引 0、1、2，不含 3）
print(text[2:5])   # 輸出：tho（索引 2、3、4，不含 5）

# 省略開始或結束
print(text[:3])    # 輸出：Pyt（從開頭到索引 2）
print(text[2:])    # 輸出：thon（從索引 2 到最後）
print(text[:])     # 輸出：Python（整個字串的複製）

# 加上間隔（step）
print(text[::2])   # 輸出：Pto（每隔 2 個取一個）
print(text[::-1])  # 輸出：nohtyP（反轉字串）