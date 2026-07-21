# 讀取整個檔案
with open("note.txt", "r", encoding="utf-8") as f:
    content = f.read()

print("檔案內容：")
print(content)


# 逐行讀取檔案
with open("note.txt", "r", encoding="utf-8") as f:
    for line_number, line in enumerate(f, 1):
        print(f"第 {line_number} 行：{line.strip()}")

        
# 附加內容（不會覆蓋原有的，而是加在最後面）
with open("note.txt", "a", encoding="utf-8") as f:
    f.write("這是新增的第四行\n")

print("內容已附加！")