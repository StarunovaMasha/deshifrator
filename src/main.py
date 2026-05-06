"""
Дешифратор для школьников и студентов
Реализация 8 алгоритмов шифрования
"""

# ============================================
# 1. Шифр Цезаря
# ============================================
ALPHABET = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'

def caesar_encrypt(text, shift):
    result = ""
    for char in text.upper():
        if char in ALPHABET:
            position = ALPHABET.index(char)
            new_position = (position + shift) % len(ALPHABET)
            result += ALPHABET[new_position]
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


# ============================================
# 2. Шифр Виженера
# ============================================
def vigenere_encrypt(text, key):
    result = ""
    key = key.upper()
    key_index = 0
    for char in text.upper():
        if char in ALPHABET:
            shift = ALPHABET.index(key[key_index % len(key)])
            position = ALPHABET.index(char)
            new_position = (position + shift) % len(ALPHABET)
            result += ALPHABET[new_position]
            key_index += 1
        else:
            result += char
    return result

def vigenere_decrypt(text, key):
    result = ""
    key = key.upper()
    key_index = 0
    for char in text.upper():
        if char in ALPHABET:
            shift = ALPHABET.index(key[key_index % len(key)])
            position = ALPHABET.index(char)
            new_position = (position - shift) % len(ALPHABET)
            result += ALPHABET[new_position]
            key_index += 1
        else:
            result += char
    return result


# ============================================
# 3. Шифр Атбаш
# ============================================
def atbash(text):
    result = ""
    for char in text.upper():
        if char in ALPHABET:
            position = ALPHABET.index(char)
            reversed_position = len(ALPHABET) - 1 - position
            result += ALPHABET[reversed_position]
        else:
            result += char
    return result


# ============================================
# 4. Пляшущие человечки
# ============================================
DANCING_MEN = {
    'А': '(^_^)А', 'Б': '(^_^)Б', 'В': '(^_^)В', 'Г': '(^_^)Г', 'Д': '(^_^)Д',
    'Е': '(^_^)Е', 'Ё': '(^_^)Ё', 'Ж': '(^_^)Ж', 'З': '(^_^)З', 'И': '(^_^)И',
    'Й': '(^_^)Й', 'К': '(^_^)К', 'Л': '(^_^)Л', 'М': '(^_^)М', 'Н': '(^_^)Н',
    'О': '(^_^)О', 'П': '(^_^)П', 'Р': '(^_^)Р', 'С': '(^_^)С', 'Т': '(^_^)Т',
    'У': '(^_^)У', 'Ф': '(^_^)Ф', 'Х': '(^_^)Х', 'Ц': '(^_^)Ц', 'Ч': '(^_^)Ч',
    'Ш': '(^_^)Ш', 'Щ': '(^_^)Щ', 'Ъ': '(^_^)Ъ', 'Ы': '(^_^)Ы', 'Ь': '(^_^)Ь',
    'Э': '(^_^)Э', 'Ю': '(^_^)Ю', 'Я': '(^_^)Я'
}

def dancing_men_encrypt(text):
    result = ""
    for char in text.upper():
        if char in DANCING_MEN:
            result += DANCING_MEN[char] + " "
        else:
            result += char + " "
    return result.strip()


# ============================================
# 5. Шифр Полибия
# ============================================
POLYBIUS_SQUARE = {}
row, col = 1, 1
for letter in ALPHABET:
    POLYBIUS_SQUARE[letter] = f"{row}{col}"
    col += 1
    if col > 6:
        col = 1
        row += 1

REVERSE_POLYBIUS = {v: k for k, v in POLYBIUS_SQUARE.items()}

def polybius_encrypt(text):
    result = ""
    for char in text.upper():
        if char in POLYBIUS_SQUARE:
            result += POLYBIUS_SQUARE[char] + " "
        else:
            result += char + " "
    return result.strip()

def polybius_decrypt(text):
    result = ""
    codes = text.split()
    for code in codes:
        if code in REVERSE_POLYBIUS:
            result += REVERSE_POLYBIUS[code]
        else:
            result += code
    return result


# ============================================
# 6. Rail Fence (Железнодорожная изгородь)
# ============================================
def rail_fence_encrypt(text, rails=3):
    fence = ["" for _ in range(rails)]
    rail = 0
    direction = 1
    for char in text:
        fence[rail] += char
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1
    return "".join(fence)

def rail_fence_decrypt(text, rails=3):
    pattern = [0] * len(text)
    rail = 0
    direction = 1
    for i in range(len(text)):
        pattern[i] = rail
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1

    result = list(text)
    index = 0
    for r in range(rails):
        for i in range(len(text)):
            if pattern[i] == r:
                result[i] = text[index]
                index += 1
    return "".join(result)


# ============================================
# 7. Шифр Вернама (XOR)
# ============================================
def vernam_encrypt(text, key):
    result = ""
    for i, char in enumerate(text.upper()):
        if char in ALPHABET:
            char_code = ALPHABET.index(char)
            key_char = key[i % len(key)].upper()
            if key_char in ALPHABET:
                key_code = ALPHABET.index(key_char)
                encrypted_code = char_code ^ key_code
                result += f"{encrypted_code:02X} "
            else:
                result += char + " "
        else:
            result += char + " "
    return result.strip()

def vernam_decrypt(text, key):
    result = ""
    codes = text.split()
    for i, code in enumerate(codes):
        try:
            encrypted_code = int(code, 16)
            key_char = key[i % len(key)].upper()
            if key_char in ALPHABET:
                key_code = ALPHABET.index(key_char)
                decrypted_code = encrypted_code ^ key_code
                result += ALPHABET[decrypted_code % len(ALPHABET)]
            else:
                result += code
        except ValueError:
            result += code
    return result


# ============================================
# 8. Азбука Морзе
# ============================================
MORSE_CODE = {
    'А': '.-', 'Б': '-...', 'В': '.--', 'Г': '--.', 'Д': '-..',
    'Е': '.', 'Ё': '.', 'Ж': '...-', 'З': '--..', 'И': '..',
    'Й': '.---', 'К': '-.-', 'Л': '.-..', 'М': '--', 'Н': '-.',
    'О': '---', 'П': '.--.', 'Р': '.-.', 'С': '...', 'Т': '-',
    'У': '..-', 'Ф': '..-.', 'Х': '....', 'Ц': '-.-.', 'Ч': '---.',
    'Ш': '----', 'Щ': '--.-', 'Ъ': '--.--', 'Ы': '-.--', 'Ь': '-..-',
    'Э': '..-..', 'Ю': '..--', 'Я': '.-.-',
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.',
    ' ': '/'
}

REVERSE_MORSE = {v: k for k, v in MORSE_CODE.items()}

def morse_encrypt(text):
    result = ""
    for char in text.upper():
        if char in MORSE_CODE:
            result += MORSE_CODE[char] + " "
        else:
            result += char + " "
    return result.strip()

def morse_decrypt(text):
    result = ""
    codes = text.split()
    for code in codes:
        if code in REVERSE_MORSE:
            result += REVERSE_MORSE[code]
        else:
            result += code
    return result


# ============================================
# Меню программы
# ============================================
def menu():
    while True:
        print("\n" + "=" * 50)
        print("      ДЕШИФРАТОР ДЛЯ ШКОЛЬНИКОВ И СТУДЕНТОВ")
        print("=" * 50)
        print("1. Шифр Цезаря")
        print("2. Шифр Виженера")
        print("3. Шифр Атбаш")
        print("4. Пляшущие человечки")
        print("5. Шифр Полибия")
        print("6. Rail Fence")
        print("7. Шифр Вернама")
        print("8. Азбука Морзе")
        print("0. Выход")
        print("-" * 50)

        choice = input("Выберите шифр (0-8): ")

        if choice == "0":
            print("До свидания!")
            break

        if choice in ["1", "2", "5", "6", "7"]:
            action = input("1 - Зашифровать, 2 - Расшифровать: ")
            text = input("Введите текст: ")

            if choice == "1":
                shift = int(input("Введите сдвиг (число): "))
                if action == "1":
                    print("Результат:", caesar_encrypt(text, shift))
                else:
                    print("Результат:", caesar_decrypt(text, shift))

            elif choice == "2":
                key = input("Введите ключ: ")
                if action == "1":
                    print("Результат:", vigenere_encrypt(text, key))
                else:
                    print("Результат:", vigenere_decrypt(text, key))

            elif choice == "5":
                if action == "1":
                    print("Результат:", polybius_encrypt(text))
                else:
                    print("Результат:", polybius_decrypt(text))

            elif choice == "6":
                rails = int(input("Количество линий (2-5): "))
                if action == "1":
                    print("Результат:", rail_fence_encrypt(text, rails))
                else:
                    print("Результат:", rail_fence_decrypt(text, rails))

            elif choice == "7":
                key = input("Введите ключ: ")
                if action == "1":
                    print("Результат:", vernam_encrypt(text, key))
                else:
                    print("Результат:", vernam_decrypt(text, key))

        elif choice == "3":
            text = input("Введите текст: ")
            print("Результат:", atbash(text))

        elif choice == "4":
            text = input("Введите текст: ")
            print("Результат:", dancing_men_encrypt(text))

        elif choice == "8":
            action = input("1 - Зашифровать, 2 - Расшифровать: ")
            text = input("Введите текст: ")
            if action == "1":
                print("Результат:", morse_encrypt(text))
            else:
                print("Результат:", morse_decrypt(text))

        else:
            print("Неверный выбор!")


if __name__ == "__main__":
    menu()