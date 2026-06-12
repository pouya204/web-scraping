import requests
data={
    "units":"metric"
}
site = "https://api.openweathermap.org/data/2.5/weather?q=Tehran&units=metric&appid={api key}"
response = requests.get(site,params=data)
print(response.json()['name'])
print(response.json()['main']['temp'])
print(response.json()['weather'][0]['description'])
