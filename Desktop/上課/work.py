import json

data = {
    "name": "秦始皇",
    "age": 114514,
    "interest": "騎北極熊",
    "friend": "Polarbear"
}

with open("YingZheng.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4,ensure_ascii=False)

print(data)
