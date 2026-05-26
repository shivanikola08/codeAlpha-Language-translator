from googletrans import Translator

translator = Translator()

print("===== Language Translator =====")

text = input("Enter text to translate: ").strip()

print("\nChoose language:")
print("1. Hindi")
print("2. Telugu")
print("3. French")

choice = input("Enter choice number: ")

languages = {
    "1": "hi",
    "2": "te",
    "3": "fr"
}

if choice not in languages:
    print("Invalid choice")
else:
    try:
        translated = translator.translate(text, dest=languages[choice])

        print("\nTranslated Text:")
        print(translated.text)

    except Exception as e:
        print("Translation Error:", e)