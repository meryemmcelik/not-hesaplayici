from flask import Flask, redirect, render_template, request, url_for

from veritabanı import calistir, tablo_olustur

from hesapla import gereken_not

app = Flask(__name__)


@app.route("/")
def ana_sayfa():
    sonuc = None
    hata = None

    if request.args:
        try:
            vize = float(request.args["vize"])
            agirlik = float(request.args["agirlik"])
            gecme = float(request.args["gecme"])
            baraj = float(request.args["baraj"])

            notlar_gecerli = all(0 <= x <= 100 for x in (vize, gecme, baraj))
            if not notlar_gecerli or not 0 <= agirlik <= 99:
                raise ValueError

            gereken = gereken_not(vize, agirlik / 100, gecme, baraj)

            if gereken > 100:
                sonuc = "Bu vize notuyla dersi geçmek mümkün değil."
            elif gereken <= 0:
                sonuc = "Geçme notuna zaten ulaştın."
            else:
                sonuc = f"Finalden en az {gereken:.1f} almalısın."
        except (KeyError, ValueError):
            hata = "Lütfen tüm alanlara geçerli değerler gir."

    return render_template("index.html", sonuc=sonuc, hata=hata)
HARFLER = ["AA", "BA", "BB", "CB", "CC", "DC", "DD", "FD", "FF"]
tablo_olustur()


@app.route("/dersler", methods=["GET", "POST"])
def dersler():
    hata = None
    if request.method == "POST":
        ad = request.form["ad"].strip()
        kredi = request.form["kredi"]
        harf = request.form["harf"]
        if ad and kredi.isdecimal() and 1 <= int(kredi) <= 30 and harf in HARFLER:
            calistir("INSERT INTO dersler (ad, kredi, harf) VALUES (?, ?, ?)",
                     (ad, int(kredi), harf))
            return redirect(url_for("dersler"))
        hata = "Bilgileri kontrol et."

    liste = calistir("SELECT id, ad, kredi, harf FROM dersler")
    return render_template("dersler.html", dersler=liste, harfler=HARFLER, hata=hata)


@app.route("/sil/<int:ders_id>", methods=["POST"])
def sil(ders_id):
    calistir("DELETE FROM dersler WHERE id = ?", (ders_id,))
    return redirect(url_for("dersler"))

if __name__ == "__main__":
    app.run(debug=True, port=5001)