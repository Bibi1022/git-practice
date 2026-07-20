total_minutes=150
rate_per_hour=30
maximum_fee=200

hours = total_minutes // 60
remaining_minutes = total_minutes % 60

if remaining_minutes > 0:
    hours += 1

    fee = hours * rate_per_hour

if fee > maximum_fee:
    fee = maximum_fee

print("停车时间为", hours, "小时")
print("总停车时间为", total_minutes, "分钟")
print("停車費用为", fee, "元")