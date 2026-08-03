import Ru2Cz_translator


TRANSCRIPTS = {
    "Есенин": "Jesenin",
    "Вересаев": "Veresajev",
    "Арсеньев": "Arseňjev",
    "Державин": "Děržavin",
    "Рождественский": "Rožděstvenskij",
    "Теплов": "Těplov",
    "Тургенев": "Turgeněv",
    "Венера": "Veněra",
    "Штерберг": "Šterberg",
    "Цандер": "Cander",
    "Потебня": "Potebňa",
    "Известия": "Izvestija",
    "Лермонтов": "Lermontov",
    "Менделеев": "Mendělejev",
    "Петровка": "Petrovka",
    "Сергей": "Sergej",
    "ёлка": "jolka",
    "Королёв": "Koroljov",
    "Семёнов-Тян-Шанский": "Semjonov-Ťan-Šanskij",
    "Фёдоров": "Fjodorov",
    "Будённый": "Buďonnyj",
    "Тёркин": "Ťorkin",
    "Огонёк": "Ogoňok",
    "Жёлтые Воды": "Žoltyje Vody",
    "шёлк": "šolk",
    "Лихачёв": "Lichačov",
    "Щёголев": "Ščogolev",
    "Эрмитаж": "Ermitaž",
    "Эренбург": "Erenburg",
    "поэзия": "poezija",
    "Иваново": "Ivanovo",
    "Иоффе": "Ioffe",
    "станции": "stancii",
    "Ильич": "Iljič",
    "съезд": "sjezd",
    "адъютант": "adjutant",
    "Горький": "Gorkij",
    "Кольцов": "Kolcov",
    "Аркадьев": "Arkaďjev",
    "Третьяков": "Treťjakov",
    "Усть-Илимск": "Usť-Ilimsk",
    "Арсеньев": "Arseňjev",
    "Быковский": "Bykovskij",
    "Юрий": "Jurij",
    "Любовь": "Ljubov",
    "Яковлев": "Jakovlev",
    "Маяковский": "Majakovskij",
    "Ляпунов": "Ljapunov",
    "Дюр": "Ďur",
    "Тютчев": "Ťutčev",
    "Нюра": "Ňura",
    "Володя": "Voloďa",
    "Тябликов": "Ťablikov",
    "Ваня": "Vaňa",
    "Зализняк": "Zalizňak",
    "Гайдар": "Gajdar",
    "Шолохов": "Šolochov",
    "Щерба": "Ščerba",
    "Александр": "Alexandr",
    "Александров": "Alexandrov",
    "Алексей": "Alexej",
    "Аксаков": "Aksakov",
    "саксаул": "saksaul",
}


def test_ru2cz():
    correct = 0

    for ru_word, correct_cz_word in TRANSCRIPTS.items():
        try:
            cz_word = Ru2Cz_translator.ru2cz(ru_word)
        except Exception as ex:
            print(f"EXC {ex.__class__.__name__} {ex}: {ru_word}")
            continue

        if cz_word != correct_cz_word.capitalize():
            print(f"NOK {ru_word}: {cz_word} != {correct_cz_word.capitalize()}")
            continue

        print(f"OK {ru_word} = {cz_word}")
        correct += 1

    print()
    print(f"{correct} out of {len(TRANSCRIPTS)} ({100 * correct / len(TRANSCRIPTS):.2f}%) of transcriptions are correct")


if __name__ == "__main__":
    test_ru2cz()
