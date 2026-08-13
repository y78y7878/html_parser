import requests


#將 requests 想成 browser

response = requests.get("https://www.google.com/")


print(response.status_code)

print("呼叫的結果(網頁內容):", response.text)