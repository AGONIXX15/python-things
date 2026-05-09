import requests

API_KEY = "B74zDcX5MYNZL06v"


url = f"https://my.meteoblue.com/packages/basic-1h_basic-day?lat=47.558&lon=7.573&apikey={
    API_KEY}"

get: requests.models.Response = requests.get(url)
if get.status_code == 200:
    print("ha respondido con exito")
else:
    print(f"error extraño response: {get.status_code}")


