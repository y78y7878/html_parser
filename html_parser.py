#將 requests 想成 browser

import requests

url = "https://tw.stock.yahoo.com/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/115.0 Safari/537.36",
    "Accept": "application/json, text/html;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Referer": "https://tw.stock.yahoo.com/",
    "Authorization": "Bearer <your_token_here>",  # 如果需要驗證
}

response = requests.get(url, headers=headers)

print(response.status_code)

print("呼叫的結果(網頁內容):", response.text)