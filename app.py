import os
import secrets

from flask import Flask, redirect, render_template, request, session, url_for

from hesapla import gereken_not
from veritabani import calistir, tablo_olustur

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"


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


KATSAYILAR = {"AA": 4.0, "BA": 3.5, "BB": 3.0, "CB": 2.5, "CC": 2.0,
              "DC": 1.5, "DD": 1.0, "FD": 0.5, "FF": 0.0}
tablo_olustur()


def kullanici_id():
    if "id" not in session:
        session["id"] = secrets.token_hex(16)
        session.permanent = True
    return session["id"]


@app.route("/dersler", methods=["GET", "POST"])
def dersler():
    sahip = kullanici_id()
    hata = None
    if request.method == "POST":
        ad = request.form["ad"].strip()
        kredi = request.form["kredi"]
        harf = request.form["harf"]
        if ad and kredi.isdecimal() and 1 <= int(kredi) <= 30 and harf in KATSAYILAR:
            calistir("INSERT INTO dersler (sahip, ad, kredi, harf) VALUES (?, ?, ?, ?)",
                     (sahip, ad, int(kredi), harf))
            return redirect(url_for("dersler"))
        hata = "Bilgileri kontrol et."

    liste = calistir("SELECT id, ad, kredi, harf FROM dersler WHERE sahip = ?", (sahip,))
    toplam_kredi = sum(d[2] for d in liste)
    ortalama = None
    if toplam_kredi:
        ortalama = sum(d[2] * KATSAYILAR[d[3]] for d in liste) / toplam_kredi

    return render_template("dersler.html", dersler=liste, harfler=KATSAYILAR,
                           hata=hata, ortalama=ortalama)


@app.route("/sil/<int:ders_id>", methods=["POST"])
def sil(ders_id):
    calistir("DELETE FROM dersler WHERE id = ? AND sahip = ?",
             (ders_id, kullanici_id()))
    return redirect(url_for("dersler"))

if __name__ == "__main__":
    app.run(debug=True, port=5001)