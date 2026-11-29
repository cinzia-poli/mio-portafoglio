from flask import Flask, render_template

app = Flask(__name__)

# dati
FILM = [
    {"titolo": "Interstellar", "autore": "Christopher Nolan", "data": "10/04/21", "valutazione": "9.5/10", "note": "film ben fatto"},
    {"titolo": "Creep", "autore": "Patrick Brace", "data": "23/07/24", "valutazione": "9.9/10", "note": "fantastico"},
    {"titolo": "Saw", "autore": "Peter Spierig", "data": "15/03/23", "valutazione": "9.0/10", "note": "figo"},
]

SERIE = [
    {"titolo": "Supernatural", "autore": "Erik Kripke", "data": "07-30/08/23", "valutazione": "9.0/10", "note": "assurdo"},
    {"titolo": "Dr. House", "autore": "David Shore", "data": "02-25/01/24", "valutazione": "9.5/10", "note": "fantastico"},
    {"titolo": "Rick and Morty", "autore": "Dan Harmon e Justin Roiloand", "data": "27-29/10/25", "valutazione": "8.9/10", "note": "figo"},
]


# home
@app.route("/")
def home():
    return render_template("index.html")


# film 
@app.route("/film")
def film():
    return render_template("sezioneFilm.html")

@app.route("/film/aggiungere")
def aggiungere_film():
    return render_template("sezioneAggiungereFilm.html", elementi=FILM)

@app.route("/film/modifica")
def modifica_film():
    return render_template("sezioneModificaFilm.html", elementi=FILM)

@app.route("/film/visualizza")
def visualizza_film():
    return render_template("sezioneVisualizzaFilm.html", elementi=FILM)


# serie 
@app.route("/serie")
def serie():
    return render_template("sezioneSerie.html")

@app.route("/serie/aggiungere")
def aggiungere_serie():
    return render_template("sezioneAggiungereSerie.html", elementi=SERIE)

@app.route("/serie/modifica")
def modifica_serie():
    return render_template("sezioneModificaSerie.html", elementi=SERIE)

@app.route("/serie/visualizza")
def visualizza_serie():
    return render_template("sezioneVisualizzaSerie.html", elementi=SERIE)


if __name__ == "__main__":
    app.run(debug=True)
