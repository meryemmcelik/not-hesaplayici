VIZE_AGIRLIK = 0.4
GECME_NOTU = 60


def gereken_not(vize, vize_agirlik, gecme_notu):
    """Dersi geçmek için finalden alınması gereken notu döndürür."""
    return (gecme_notu - vize * vize_agirlik) / (1 - vize_agirlik)


def not_al(mesaj):
    """0-100 arası geçerli bir not girilene kadar sorar."""
    while True:
        try:
            deger = float(input(mesaj).replace(",", "."))
        except ValueError:
            print("Lütfen bir sayı gir.")
            continue

        if 0 <= deger <= 100:
            return deger
        print("Not 0 ile 100 arasında olmalı.")


vize = not_al("Vize notun: ")
gereken = gereken_not(vize, VIZE_AGIRLIK, GECME_NOTU)

if gereken > 100:
    print("Bu vize notuyla dersi geçmek mümkün değil.")
elif gereken <= 0:
    print("Geçme notuna zaten ulaştın.")
else:
    print(f"Finalden en az {gereken:.1f} almalısın.")