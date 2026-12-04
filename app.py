from flask import Flask, render_template, request, redirect, url_for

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


# menu
MENU_HOME = [("Film", "film"), ("Serie Tv", "serie")]
MENU_FILM = [("Aggiungere", "aggiungere_film"), ("Modificare", "modifica_film"),
             ("Visualizzare", "visualizza_film"), ("Home", "home")]
MENU_SERIE = [("Aggiungere", "aggiungere_serie"), ("Modificare", "modifica_serie"),
              ("Visualizzare", "visualizza_serie"), ("Home", "home")]

"""
def suffisso():
    return (suffisso)
"""


# home
@app.route("/")
def home():
    return render_template("index.html", menu=MENU_HOME)


# film
@app.route("/film")
def film():
    return render_template("sezioneFilm.html", menu=MENU_FILM)

@app.route("/film/aggiungere")
def aggiungere_film():
    return render_template("sezioneAggiungereFilm.html", elementi=FILM, menu=MENU_FILM)

@app.route("/film/modifica")
def modifica_film():
    return render_template("sezioneModificaFilm.html", elementi=FILM, menu=MENU_FILM)

@app.route("/film/visualizza")
def visualizza_film():
    return render_template("sezioneVisualizzaFilm.html", elementi=FILM, menu=MENU_FILM)


# serie
@app.route("/serie")
def serie():
    return render_template("sezioneSerie.html", menu=MENU_SERIE)

@app.route("/serie/aggiungere")
def aggiungere_serie():
    return render_template("sezioneAggiungereSerie.html", elementi=SERIE, menu=MENU_SERIE)

@app.route("/serie/modifica")
def modifica_serie():
    return render_template("sezioneModificaSerie.html", elementi=SERIE, menu=MENU_SERIE)

@app.route("/serie/visualizza")
def visualizza_serie():
    return render_template("sezioneVisualizzaSerie.html", elementi=SERIE, menu=MENU_SERIE)


if __name__ == "__main__":
    app.run(debug=True)
