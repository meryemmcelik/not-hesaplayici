VIZE_AGIRLIK = 0.4
GECME_NOTU = 60
FINAL_BARAJI = 50


def gereken_not(vize, vize_agirlik, gecme_notu, baraj=0):
    """Dersi geçmek için finalden alınması gereken notu döndürür."""
    hesap = (gecme_notu - vize * vize_agirlik) / (1 - vize_agirlik)
    return max(hesap, baraj)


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


if __name__ == "__main__":
    vize = not_al("Vize notun: ")
    gereken = gereken_not(vize, VIZE_AGIRLIK, GECME_NOTU, FINAL_BARAJI)

    if gereken > 100:
        print("Bu vize notuyla dersi geçmek mümkün değil.")
    elif gereken <= 0:
        print("Geçme notuna zaten ulaştın.")
    else:
        print(f"Finalden en az {gereken:.1f} almalısın.")