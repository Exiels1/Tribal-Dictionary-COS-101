words = {
    "Apple": {
        "Hausa": "Tuffa",
        "Yoruba": "Apu",
        "Idoma": "ikpochi",
        "Rakuba": "Amanguro Amimise"
    },

    "Water": {
        "Hausa": "Ruwa",
        "Yoruba": "Omi",
        "Idoma": "Enyinkpo",
        "Rakuba": "Imah"
    },

    "Book": {
        "Hausa": "Littafi",
        "Yoruba": "Iwe",
        "Idoma": "Okpa",
        "Rakuba": "Atakarda"
    },

    "Happy": {
        "Hausa": "Farin ciki / Murna",
        "Yoruba": "Ayo",
        "Idoma": "ogweye",
        "Rakuba": "Imesh"
    },

    "School": {
        "Hausa": "Makaranta",
        "Yoruba": "Ile-eko",
        "Idoma": "Unokpa",
        "Rakuba": "Kachi imasa iwak"
    },

    "Dog": {
        "Hausa": "Kare",
        "Yoruba": "Aja",
        "Idoma": "Ewo",
        "Rakuba": "Iwu"
    },

    "Sun": {
        "Hausa": "Rana",
        "Yoruba": "Oorun",
        "Idoma": "Eno",
        "Rakuba": "Uhel"
    },

    "House": {
        "Hausa": "Gida",
        "Yoruba": "Ile",
        "Idoma": "Ole",
        "Rakuba": "Kikoh"
    },

    "Chair": {
        "Hausa": "Kujera",
        "Yoruba": "Aga",
        "Idoma": "Ochi",
        "Rakuba": "Ikujira"
    },

    "Money": {
        "Hausa": "Kuɗi",
        "Yoruba": "Owo",
        "Idoma": "ijeh",
        "Rakuba": "Inkarahi"
    },

    "River": {
        "Hausa": "Kogi",
        "Yoruba": "Odo",
        "Idoma": "okpa",
        "Rakuba": "Edeam"
    },

    "Flower": {
        "Hausa": "Fure",
        "Yoruba": "Ododo",
        "Idoma": "ododo",
        "Rakuba": "Kuvu kuchiching"
    },

    "Bread": {
        "Hausa": "Burodi",
        "Yoruba": "Buredi",
        "Idoma": "igbo",
        "Rakuba": "Ebredi"
    },

    "Car": {
        "Hausa": "Mota",
        "Yoruba": "Oko ayokele",
        "Idoma": "Umoto",
        "Rakuba": "Umatu"
    },

    "Moon": {
        "Hausa": "Wata",
        "Yoruba": "Osupa",
        "Idoma": "Oya",
        "Rakuba": "Uhel"
    },

    "Friend": {
        "Hausa": "Aboki",
        "Yoruba": "Ore",
        "Idoma": "oklobia",
        "Rakuba": "Uzanamui"
    },

    "Table": {
        "Hausa": "Tebur",
        "Yoruba": "Tabili",
        "Idoma": "ochi olode chor",
        "Rakuba": "Etebur"
    },

    "Rain": {
        "Hausa": "Ruwan sama",
        "Yoruba": "Ojo",
        "Idoma": "Owo",
        "Rakuba": "Awuru"
    },

    "Bird": {
        "Hausa": "Tsuntsu",
        "Yoruba": "Eye",
        "Idoma": "igbano",
        "Rakuba": "Ingyul"
    },

    "Light": {
        "Hausa": "Haske",
        "Yoruba": "Imole",
        "Idoma": "ola omebe",
        "Rakuba": "Bachai"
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
