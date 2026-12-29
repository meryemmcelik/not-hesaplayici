from flask import Flask, render_template, request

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


if __name__ == "__main__":
    app.run(debug=True, port=5001)