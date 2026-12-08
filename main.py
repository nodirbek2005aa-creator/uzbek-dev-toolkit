
import json
import secrets
import string


def format_json():
    data = input("\nJSON kiriting: ")

    try:
        result = json.loads(data)
        print("\nNatija:")
        print(json.dumps(result, indent=4, ensure_ascii=False))
    except json.JSONDecodeError:
        print("Xato: JSON formati noto'g'ri!")


def clean_text():
    text = input("\nMatn kiriting: ")
    result = " ".join(text.split())

    print("\nTozalangan matn:")
    print(result)


def password_generator():
    try:
        length = int(input("\nParol uzunligi (8-128): "))

        if not 8 <= length <= 128:
            print("Uzunlik 8 dan 128 gacha bo'lishi kerak!")
            return

        characters = string.ascii_letters + string.digits + "!@#$%&*"
        password = "".join(
            secrets.choice(characters) for _ in range(length)
        )

        print("\nYangi parol:", password)

    except ValueError:
        print("Faqat son kiriting!")


def main():
    while True:
        print("\n=== UZBEK DEV TOOLKIT ===")
        print("1. JSON Formatter")
        print("2. Text Cleaner")
        print("3. Password Generator")
        print("0. Exit")

        choice = input("\nTanlang: ")

        if choice == "1":
            format_json()
        elif choice == "2":
            clean_text()
        elif choice == "3":
            password_generator()
        elif choice == "0":
            print("Dastur tugadi!")
            break
        else:
            print("Noto'g'ri tanlov!")


if __name__ == "__main__":
    main()
