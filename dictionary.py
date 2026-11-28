words = {
    "Apple": {
        "Hausa": "Tuffa",
        "Yoruba": "Apu",
        "Idoma": "ikpochi",
        "Rakuba": "Amanguro Amimise",
        "Igbo": "Apụl"
    },

    "Water": {
        "Hausa": "Ruwa",
        "Yoruba": "Omi",
        "Idoma": "Enyinkpo",
        "Rakuba": "Imah",
        "Igbo": "Mmiri"
    },

    "Book": {
        "Hausa": "Littafi",
        "Yoruba": "Iwe",
        "Idoma": "Okpa",
        "Rakuba": "Atakarda",
        "Igbo": "Akwụkwọ"
    },

    "Happy": {
        "Hausa": "Farin ciki / Murna",
        "Yoruba": "Ayo",
        "Idoma": "ogweye",
        "Rakuba": "Imesh",
        "Igbo": "Obi ụtọ"
    },

    "School": {
        "Hausa": "Makaranta",
        "Yoruba": "Ile-eko",
        "Idoma": "Unokpa",
        "Rakuba": "Kachi imasa iwak",
        "Igbo": "Ụlọ akwụkwọ"
    },

    "Dog": {
        "Hausa": "Kare",
        "Yoruba": "Aja",
        "Idoma": "Ewo",
        "Rakuba": "Iwu",
        "Igbo": "Nkịta"
    },

    "Sun": {
        "Hausa": "Rana",
        "Yoruba": "Oorun",
        "Idoma": "Eno",
        "Rakuba": "Uhel",
        "Igbo": "Anyanwụ"
    },

    "House": {
        "Hausa": "Gida",
        "Yoruba": "Ile",
        "Idoma": "Ole",
        "Rakuba": "Kikoh",
        "Igbo": "Ụlọ"
    },

    "Chair": {
        "Hausa": "Kujera",
        "Yoruba": "Aga",
        "Idoma": "Ochi",
        "Rakuba": "Ikujira",
        "Igbo": "Oche"
    },

    "Money": {
        "Hausa": "Kuɗi",
        "Yoruba": "Owo",
        "Idoma": "ijeh",
        "Rakuba": "Inkarahi",
        "Igbo": "Ego"
    },

    "River": {
        "Hausa": "Kogi",
        "Yoruba": "Odo",
        "Idoma": "okpa",
        "Rakuba": "Edeam",
        "Igbo": "Osimiri"
    },

    "Flower": {
        "Hausa": "Fure",
        "Yoruba": "Ododo",
        "Idoma": "ododo",
        "Rakuba": "Kuvu kuchiching",
        "Igbo": "Ifuru"
    },

    "Bread": {
        "Hausa": "Burodi",
        "Yoruba": "Buredi",
        "Idoma": "igbo",
        "Rakuba": "Ebredi",
        "Igbo": "Achịcha"
    },

    "Car": {
        "Hausa": "Mota",
        "Yoruba": "Oko ayokele",
        "Idoma": "Umoto",
        "Rakuba": "Umatu",
        "Igbo": "Ụgbọ ala"
    },

    "Moon": {
        "Hausa": "Wata",
        "Yoruba": "Osupa",
        "Idoma": "Oya",
        "Rakuba": "Uhel",
        "Igbo": "Ọnwa"
    },

    "Friend": {
        "Hausa": "Aboki",
        "Yoruba": "Ore",
        "Idoma": "oklobia",
        "Rakuba": "Uzanamui",
        "Igbo": "Enyi"
    },

    "Table": {
        "Hausa": "Tebur",
        "Yoruba": "Tabili",
        "Idoma": "ochi olode chor",
        "Rakuba": "Etebur",
        "Igbo": "Tebụl"
    },

    "Rain": {
        "Hausa": "Ruwan sama",
        "Yoruba": "Ojo",
        "Idoma": "Owo",
        "Rakuba": "Awuru",
        "Igbo": "Mmiri ozuzo"
    },

    "Bird": {
        "Hausa": "Tsuntsu",
        "Yoruba": "Eye",
        "Idoma": "igbano",
        "Rakuba": "Ingyul",
        "Igbo": "Nnụnụ"
    },

    "Light": {
        "Hausa": "Haske",
        "Yoruba": "Imole",
        "Idoma": "ola omebe",
        "Rakuba": "Bachai",
        "Igbo": "Ìhè"
    }
}


while True:
    word = input("Enter an English word: ").title()

    if word == "":
        break

    if word in words:
        for language in words[word]:
            print(language + ":", words[word][language])
    else:
        print("Word not found")