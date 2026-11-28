words = {
    "Apple": {
        "Hausa": "Tuffa",
        "Idoma": "ikpochi",
        "Rakuba": "Amanguro Amimise"
    },

    "Water": {
        "Hausa": "Ruwa",
        "Idoma": "Enyinkpo",
        "Rakuba": "Imah"
    },

    "Book": {
        "Hausa": "Littafi",
        "Idoma": "Okpa",
        "Rakuba": "Atakarda"
    },

    "Happy": {
        "Hausa": "Farin ciki / Murna",
        "Idoma": "ogweye",
        "Rakuba": "Imesh"
    },

    "School": {
        "Hausa": "Makaranta",
        "Idoma": "Unokpa",
        "Rakuba": "Kachi imasa iwak"
    },

    "Dog": {
        "Hausa": "Kare",
        "Idoma": "Ewo",
        "Rakuba": "Iwu"
    },

    "Sun": {
        "Hausa": "Rana",
        "Idoma": "Eno",
        "Rakuba": "Uhel"
    },

    "House": {
        "Hausa": "Gida",
        "Idoma": "Ole",
        "Rakuba": "Kikoh"
    },

    "Chair": {
        "Hausa": "Kujera",
        "Idoma": "Ochi",
        "Rakuba": "Ikujira"
    },

    "Money": {
        "Hausa": "Kuɗi",
        "Idoma": "ijeh",
        "Rakuba": "Inkarahi"
    },

    "River": {
        "Hausa": "Kogi",
        "Idoma": "okpa",
        "Rakuba": "Edeam"
    },

    "Flower": {
        "Hausa": "Fure",
        "Idoma": "ododo",
        "Rakuba": "Kuvu kuchiching"
    },

    "Bread": {
        "Hausa": "Burodi",
        "Idoma": "igbo",
        "Rakuba": "Ebredi"
    },

    "Car": {
        "Hausa": "Mota",
        "Idoma": "Umoto",
        "Rakuba": "Umatu"
    },

    "Moon": {
        "Hausa": "Wata",
        "Idoma": "Oya",
        "Rakuba": "Uhel"
    },

    "Friend": {
        "Hausa": "Aboki",
        "Idoma": "oklobia",
        "Rakuba": "Uzanamui"
    },

    "Table": {
        "Hausa": "Tebur",
        "Idoma": "ochi olode chor",
        "Rakuba": "Etebur"
    },

    "Rain": {
        "Hausa": "Ruwan sama",
        "Idoma": "Owo",
        "Rakuba": "Awuru"
    },

    "Bird": {
        "Hausa": "Tsuntsu",
        "Idoma": "igbano",
        "Rakuba": "Ingyul"
    },

    "Light": {
        "Hausa": "Haske",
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