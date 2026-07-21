# 寫入檔案
with open("note.txt", "w", encoding="utf-8") as f:
    f.write("這是我的第一個檔案\n")
    f.write("Python 好好玩！\n")
    f.write("今天天氣很好\n")

print("檔案寫入完成！")