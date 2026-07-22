import json

data = {
    "名子": "北極熊",
    "年紀": 8000
}

with open("config.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4,ensure_ascii=False)

print(data)