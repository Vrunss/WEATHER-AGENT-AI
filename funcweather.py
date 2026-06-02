import requests
def weather(city):
    response = requests.get("https://wttr.in/{city}?format=j1")
    return  response.json()['current_condition'][0]["FeelsLikeC"]

print(weather("ahmedabad"))
print(weather("gandhinagar"))
print(weather("surat"))
print(weather("vadodra"))
