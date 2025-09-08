import requests

api_key = "a985af485646432eb1c44a8838dda00d"

MY_LAT = 51.507351 # Your latitude
MY_LONG = -0.127758 # Your longitude

parameters = {
    "lat" : MY_LAT,
    "lon" : MY_LONG,
    "appid" :api_key,
}

response = requests.get(url="https://api.openweathermap.org/data/2.5/forecast", params=parameters)
# print(response.status_code) #if it is okay then print 200
response.raise_for_status()
data = response.json()
# print(data)
