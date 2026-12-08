import json

def format_json():
    print("JSON matnini kiriting:")
    data = input()

    try:
        result = json.loads(data)
        print(json.dumps(result, indent=4, ensure_ascii=False))
    except json.JSONDecodeError:
        print("Xato: JSON formati noto'g'ri!")

print("=== Uzbek Dev Toolkit ===")
format_json()