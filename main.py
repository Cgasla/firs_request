import requests

r = requests.get('https://httpbin.org/delay/1', timeout=3)

print(r)