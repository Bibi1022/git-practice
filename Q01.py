n=int(input())
data_str =input()
data_str=data_str.split(" ")
data_int =[int(str_i) for str_i in data_str]
data_int.sort()
data_str =[str(int_i) for int_i in data_int]
print(" ".join(data_str))
result = "best case"
for i in range (len(data_int)):
    if data_int[i] < 60:
        result = data_int[i]
print(result)
result = "worst case"
for i in range (len(data_int)):
    if data_int[i] >=60:
        result = data_int[i]
        break
print(result)