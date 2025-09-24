import requests
from math import ceil

url = "https://catfact.ninja/facts"
response = requests.get(url)
data = response.json()
total = data["total"]
per_page = data["per_page"]
last_page = ceil(total / per_page)
params = {"page": last_page}
response = requests.get(url, params=params)
data = response.json()
facts = data["data"]
shortest_fact = min(facts, key=lambda fact: fact["length"])

# Альтернативный способ - явный линейный перебор через цикл
# shortest_fact = facts[0]
# for fact in facts:
#    if fact["length"] < shortest_fact["length"]:
#        shortest_fact = fact

print(shortest_fact["fact"])
