from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return render_templates("index.html")

@app.route("/film")
def film():
    return render_templates("sezioneFilm.html")

@app.route("/filmVisualizza")
def filmVisualizza():
    return render_templates("sezioneVisualizzaFilm.html")

@app.route("/filmModifica")
def filmModifica():
    return render_templates("sezioneModificaFilm.html")

@app.route("/filmAggiungi")
def filmAggiungi():
    return render_templates("sezioneAggiungereFilm.html")

@app.route("/serie")
def serie():
    return render_templates("sezioneSerie.html")

@app.route("/serieVisualizza")
def serieVisualizza():
    return render_templates("sezioneVisualizzaSerie.html")

@app.route("/serieModifica")
def serieModifica():
    return render_templates("sezioneModificaSerie.html")

@app.route("/serieAggiungi")
def serieAggiungi():
    return render_templates("sezioneAggiungereSerie.html")

if __name__ == "__main__":
    app.run(debug=True)
