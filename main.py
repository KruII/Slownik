meme_dict = {
    "CRINGE": "Coś wyjątkowo dziwnego lub zawstydzającego",
    "LOL": "Częsta reakcja na coś zabawnego",
}

for i in range(5):  
    word = input("Wpisz słowo, którego nie rozumiesz: ").upper()
    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("Słowa nie ma w słowniku")
