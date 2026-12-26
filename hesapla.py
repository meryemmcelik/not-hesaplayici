vize = float(input("Vize notun: "))
vize_agirlik = 0.4
gecme_notu = 60

gereken = (gecme_notu - vize * vize_agirlik) / (1 - vize_agirlik)
if gereken > 100:
    print("Bu vize notuyla dersi geçmek mümkün değil.")
elif gereken <= 0:
    print("Geçme notuna zaten ulaştın.")
else:
    print(f"Finalden en az {gereken:.1f} almalısın.")