import json
import ssl
from urllib.request import urlopen

# 這是一個台灣環保署提供的空氣品質資料 API，回傳最新的空氣品質資訊
# https://data.gov.tw/dataset/40448
url = "https://data.moenv.gov.tw/api/v2/aqx_p_432?api_key=e75b1660-e564-4107-aad5-a8be1f905dd9&limit=1000&sort=ImportDate%20desc&format=JSON"

# 建立不驗證 SSL 憑證的 context（僅用於測試環境）
ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE

with urlopen(url, context=ssl_context) as response:
    data = json.load(response)

if isinstance(data, dict):
    records = data.get("records", [])
elif isinstance(data, list):
    records = data
else:
    records = []
if len(records) == 0:
    print("沒有取得資料")
else:
    first = records[1]
    print(f"測站：{first.get('sitename')}")
    print(f"AQI：{first.get('aqi')}")
    print(f"狀態：{first.get('status')}")