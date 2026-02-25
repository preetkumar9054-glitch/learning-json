import requests
import json

response = requests.get("https://github.com/preetkumar9054-glitch/learning-json/commit/78e06ba38b04e16dd8d8613b76bb2b6beec5d0b2")
data = response.json()

print(data)