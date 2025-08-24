import secrets
import string
import random

def generate_password(length: int = 8) -> str:
    if length < 4:
        raise ValueError("Uzunluk en az 4 olmalı (küçük, büyük, rakam, özel karakter için).")

   
    lowers = string.ascii_lowercase
    uppers = string.ascii_uppercase
    digits = string.digits
    puncts = string.punctuation

   
    password_chars = [
        secrets.choice(lowers),
        secrets.choice(uppers),
        secrets.choice(digits),
        secrets.choice(puncts)
    ]

    
    all_chars = lowers + uppers + digits + puncts
    password_chars += [secrets.choice(all_chars) for _ in range(length - 4)]

    
    random.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)


print(generate_password(8))