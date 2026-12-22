import pytest

from caesar import encrypt, decrypt


@pytest.mark.parametrize("shift, text, expected", [
    (3, "Hello, world!", "Khoor, zruog!"),
    (-3, "Khoor, zruog!", "Hello, world!"),
    (1, "xyz XYZ", "yza YZA"),
    (29, "abc", "def"),
    (5, "Привет 123", "Фхнжйч 123"),
    (1, "Ежяё Я", "Ёзаж А"),
])
def test_encrypt(tmp_path, shift, text, expected):
    file=tmp_path / "open.txt"
    file.write_text(text, encoding="utf-8")
    assert encrypt(shift, file)==expected


@pytest.mark.parametrize("shift", [3, -3, 0, 100])
def test_decrypt(tmp_path, shift):
    file = tmp_path / "encrypted.txt"
    file.write_text("Hello, world!", encoding="utf-8")
    file.write_text(encrypt(shift, file), encoding="utf-8")
    assert decrypt(shift, file)=="Hello, world!"
