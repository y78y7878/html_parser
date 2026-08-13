#將 requests 想成 browser

import requests

url = "https://tw.stock.yahoo.com/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/115.0 Safari/537.36",
    "Accept": "application/json, text/html;q=0.9,*/*;q=0.8",
    "Accept-Language": "zh-TW,zh;q=0.9,en;q=0.8",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
}


response = requests.get(url, headers=headers)
response.encoding = "utf-8" 
print(response.status_code)

print("呼叫的結果(網頁內容):", response.text)

with open("C://proj/y78y7878/news/yahoo_stock.html", "w", encoding="utf-8") as file:
    file.write(response.text)