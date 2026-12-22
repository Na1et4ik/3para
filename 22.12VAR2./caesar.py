def shift_text(shift, text):
    alphabets = [
        "abcdefghijklmnopqrstuvwxyz",
        "абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
    ]
    result=""
    for char in text:
        new_char=char
        for alphabet in alphabets:
            if char.lower() in alphabet:
                index=(alphabet.index(char.lower())+shift)%len(alphabet)
                new_char=alphabet[index]
                if char.isupper():
                    new_char=new_char.upper()
        result+=new_char
    return result


def encrypt(shift, filename):
    with open(filename, "r", encoding="utf-8") as file:
        text=file.read()
    return shift_text(shift, text)


def decrypt(shift, filename):
    with open(filename, "r", encoding="utf-8") as file:
        text=file.read()
    return shift_text(-shift, text)


if __name__=="__main__":
    text=input("Введите английский или русский текст: ")
    shift=int(input("Введите сдвиг: "))

    with open("open.txt", "w", encoding="utf-8") as file:
        file.write(text)

    encrypted=encrypt(shift, "open.txt")
    print("Зашифрованный текст:", encrypted)

    with open("encrypted.txt", "w", encoding="utf-8") as file:
        file.write(encrypted)

    decrypted=decrypt(shift, "encrypted.txt")
    print("Расшифрованный текст:", decrypted)

    with open("decrypted.txt", "w", encoding="utf-8") as file:
        file.write(decrypted)
