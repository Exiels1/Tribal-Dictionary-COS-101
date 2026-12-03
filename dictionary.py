
from tkinter import Entry, Label, Tk, Button, StringVar
from tkinter import ttk

window = Tk()
window.title("Tribal Dictionary")
window.geometry("500x300")

entry = Entry(window)
entry.pack()

language = StringVar()

dropdown = ttk.Combobox(
    window,
    textvariable=language,
    values=["Hausa", "Yoruba", "Idoma", "Rukuba", "Igbo"],
    state="readonly"
)
dropdown.pack()

dropdown.set("Select Language")


result = StringVar()

result_label = Label(window, textvariable=result)
result_label.pack()

words = {
    "Apple": {
        "Hausa": "Tuffa",
        "Yoruba": "Apu",
        "Idoma": "ikpochi",
        "Rukuba": "Amanguro Amimise",
        "Igbo": "Apụl"
    },

    "Water": {
        "Hausa": "Ruwa",
        "Yoruba": "Omi",
        "Idoma": "Enyinkpo",
        "Rukuba": "Imah",
        "Igbo": "Mmiri"
    },

    "Book": {
        "Hausa": "Littafi",
        "Yoruba": "Iwe",
        "Idoma": "Okpa",
        "Rukuba": "Atakarda",
        "Igbo": "Akwụkwọ"
    },

    "Happy": {
        "Hausa": "Farin ciki / Murna",
        "Yoruba": "Ayo",
        "Idoma": "ogweye",
        "Rukuba": "Imesh",
        "Igbo": "Obi ụtọ"
    },

    "School": {
        "Hausa": "Makaranta",
        "Yoruba": "Ile-eko",
        "Idoma": "Unokpa",
        "Rukuba": "Kachi imasa iwak",
        "Igbo": "Ụlọ akwụkwọ"
    },

    "Dog": {
        "Hausa": "Kare",
        "Yoruba": "Aja",
        "Idoma": "Ewo",
        "Rukuba": "Iwu",
        "Igbo": "Nkịta"
    },

    "Sun": {
        "Hausa": "Rana",
        "Yoruba": "Oorun",
        "Idoma": "Eno",
        "Rukuba": "Uhel",
        "Igbo": "Anyanwụ"
    },

    "House": {
        "Hausa": "Gida",
        "Yoruba": "Ile",
        "Idoma": "Ole",
        "Rukuba": "Kikoh",
        "Igbo": "Ụlọ"
    },

    "Chair": {
        "Hausa": "Kujera",
        "Yoruba": "Aga",
        "Idoma": "Ochi",
        "Rukuba": "Ikujira",
        "Igbo": "Oche"
    },

    "Money": {
        "Hausa": "Kuɗi",
        "Yoruba": "Owo",
        "Idoma": "ijeh",
        "Rukuba": "Inkarahi",
        "Igbo": "Ego"
    },

    "River": {
        "Hausa": "Kogi",
        "Yoruba": "Odo",
        "Idoma": "okpa",
        "Rukuba": "Edeam",
        "Igbo": "Osimiri"
    },

    "Flower": {
        "Hausa": "Fure",
        "Yoruba": "Ododo",
        "Idoma": "ododo",
        "Rukuba": "Kuvu kuchiching",
        "Igbo": "Ifuru"
    },

    "Bread": {
        "Hausa": "Burodi",
        "Yoruba": "Buredi",
        "Idoma": "igbo",
        "Rukuba": "Ebredi",
        "Igbo": "Achịcha"
    },

    "Car": {
        "Hausa": "Mota",
        "Yoruba": "Oko ayokele",
        "Idoma": "Umoto",
        "Rukuba": "Umatu",
        "Igbo": "Ụgbọ ala"
    },

    "Moon": {
        "Hausa": "Wata",
        "Yoruba": "Osupa",
        "Idoma": "Oya",
        "Rukuba": "Uhel",
        "Igbo": "Ọnwa"
    },

    "Friend": {
        "Hausa": "Aboki",
        "Yoruba": "Ore",
        "Idoma": "oklobia",
        "Rukuba": "Uzanamui",
        "Igbo": "Enyi"
    },

    "Table": {
        "Hausa": "Tebur",
        "Yoruba": "Tabili",
        "Idoma": "ochi olode chor",
        "Rukuba": "Etebur",
        "Igbo": "Tebụl"
    },

    "Rain": {
        "Hausa": "Ruwan sama",
        "Yoruba": "Ojo",
        "Idoma": "Owo",
        "Rukuba": "Awuru",
        "Igbo": "Mmiri ozuzo"
    },

    "Bird": {
        "Hausa": "Tsuntsu",
        "Yoruba": "Eye",
        "Idoma": "igbano",
        "Rukuba": "Ingyul",
        "Igbo": "Nnụnụ"
    },

    "Light": {
        "Hausa": "Haske",
        "Yoruba": "Imole",
        "Idoma": "ola omebe",
        "Rukuba": "Bachai",
        "Igbo": "Ìhè"
    }
}


def search_word():
    word = entry.get().title()
    lang = language.get()

    if word in words:
        result.set(words[word][lang])
    else:
        result.set("Word not found")


button = Button(
    window,
    text="Translate",
    command=search_word
)
button.pack()

window.mainloop()
