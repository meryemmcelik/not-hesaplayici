vize = float(input("Vize notun: "))
vize_agirlik = 0.4
gecme_notu = 60

gereken = (gecme_notu - vize * vize_agirlik) / (1 - vize_agirlik)
print(f"Finalden en az {max(0, gereken):.1f} almalısın.")