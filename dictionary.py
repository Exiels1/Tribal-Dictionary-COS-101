words = {
    "Apple": {
        "Hausa": "Tuffa",
        "Yoruba": "Apu",
        "Idoma": "",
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
        "Idoma": "",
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
        "Idoma": "",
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
        "Idoma": "",
        "Rakuba": "Inkarahi"
    },

    "River": {
        "Hausa": "Kogi",
        "Yoruba": "Odo",
        "Idoma": "",
        "Rakuba": "Edeam"
    },

    "Flower": {
        "Hausa": "Fure",
        "Yoruba": "Ododo",
        "Idoma": "",
        "Rakuba": "Kuvu kuchiching"
    },

    "Bread": {
        "Hausa": "Burodi",
        "Yoruba": "Buredi",
        "Idoma": "",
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
        "Idoma": "Okpa",
        "Rakuba": "Uzanamui"
    },

    "Table": {
        "Hausa": "Tebur",
        "Yoruba": "Tabili",
        "Idoma": "",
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
        "Idoma": "",
        "Rakuba": "Ingyul"
    },

    "Light": {
        "Hausa": "Haske",
        "Yoruba": "Imole",
        "Idoma": "",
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
