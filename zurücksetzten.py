
import json

with open("bahnen.json", "r", encoding="utf-8") as f:
    null = json.loads(f.read())
for i in range(1, 999):
    null[str(i)]["bahnen"] = 0
    null[str(i)]["name"] = ""
    null[str(i)]["gruppe"] = ""
with open("bahnen.json", "w", encoding="utf-8") as f:
    json.dump(null , f, indent=2, ensure_ascii=False)
    