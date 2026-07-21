data_str =input()
data_str=data_str.split(" ")
data_int =[int(str_i) for str_i in data_str]
data_int.sort()
data_str =[str(int_i) for int_i in data_int]
print(" ".join(data_str))
if data_int[2] >= data_int[0] + data_int[1]:
    print("No")
elif data_int[2]**2 == data_int[1]**2 + data_int[0]**2:
    print("Right")
elif data_int[2]**2 > data_int[1]**2 + data_int[0]**2:
    print("Obtuse")
elif data_int[2]**2 < data_int[1]**2 + data_int[0]**2:
    print("Acute")