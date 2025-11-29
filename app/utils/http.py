import requests


def http_get(url, params=None, timeout=10):
    r = requests.get(url, params=params, timeout=timeout, headers={
        "User-Agent": "WeatherAPI/2.0 (https://open-meteo.com/)"
    })
    r.raise_for_status()
    return r.json()
