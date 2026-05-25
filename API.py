import requests

API_KEY = "9ae0084092252a38711def6a240792d8"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

city = input("Enter city name: ").strip()

response = requests.get(
    url=BASE_URL,
    params={
        "q": city,
        "appid": API_KEY,
        "units": "metric",
    }
)

print(f"\nStatus Code : {response.status_code}")
print(f"URL Called  : {response.url}\n")

if response.status_code == 200:
    data = response.json()

    print(f"City        : {data['name']}, {data['sys']['country']}")
    print(f"Condition   : {data['weather'][0]['description'].capitalize()}")
    print(f"Temperature : {round(data['main']['temp'])}°C")
    print(f"Feels Like  : {round(data['main']['feels_like'])}°C")
    print(f"Humidity    : {data['main']['humidity']}%")
    print(f"Wind Speed  : {data['wind']['speed']} m/s")
    print(f"Pressure    : {data['main']['pressure']} hPa")
    print(f"Visibility  : {data.get('visibility', 0) / 1000:.1f} km")

else:
    error = response.json()
    print(f"Error {response.status_code}: {error.get('message', 'Something went wrong')}")