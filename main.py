import random
def game():
    question={
        "Nədir o qədər kövrəkdir ki, deyiləndə belə qırılır?  A)bel B)bas C)findiq D)sükut":"D",
        "Hansı söz yalnız bir hərfdən ibarətdir və əvvəlində və sonunda “e” hərfi var?   A)ele B)zərf C)sifet D)adam":"B",
        "“Judah Moona” əsərinin müəllifi kimdir?  A)Tolstoy B)Delgado C)Respir D)adam mattehew":"C",
        "Frankenstein romanını kim yazıb?   A)Mary Shelley B)Autumn Thompson C)Derrick Maynard D)Eric Stark":"A",


        "Dünyanın ən uzun çayı hansıdır?  A)Nil B)Amazon C)Yangtze D)Missisipi":"A",
        "Kompüterin “beyni” hansı hissədir?  A) RAM B) CPU C) ROM D) Hard disk":"B",
        "H₂O hansı maddəni ifadə edir?  A) Oksigen B) Hidrogen C) Su D) Karbon qazı": "B",

        "Azərbaycanın prezidenti kimdir?  A) trump B) obama C) İlham əiyev D) yusif": "C",

        "Dörd hərfi olan, bəzən doqquz hərfi olan, amma heç vaxt beşi olmayan nədir?   A) Qreypfrut B) Atlantik C) Arctic D)  Telefon": "A",
        "Mən həyatda deyiləm, amma böyüyürəm; Ağciyərlərim yoxdur, amma havaya ehtiyacım var; Ağzım yoxdur, amma su məni öldürür. Mən nəyəm?  A) Oksigen B) yanğın C) od D) CO₂": "C",
        }
    print("Welcome to game!")

    i=0
    while i<10:
        i+=1
        question = random.choice(list(question.keys()))
        right_answer = question[question]
        print(f"Question: {question}")
        while True:
            try:
                answer = input("Enter your response").strip()
                if answer.lower() == right_answer.lower():
                    print("Congratulations!")
                    break
                else:
                    raise ValueError("Wrong!")
            except Exception as e:
                print(e)
game()