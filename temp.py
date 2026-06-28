import json

a = {"Coins": 200, "Transport": "potushnolitak", "Inventory": []}

with open("playerinfo.json", "w") as file:
    json.dump(a,file)