ru_to_cz = {
    "А": "A",
    "Б": "B",
    "В": "V",
    "Г": "G",
    "Д": "D",
    "Е": "E",
    "Ё": "JO",
    "Ж": "Ž",
    "З": "Z",
    "И": "I",
    "Й": "J",
    "К": "K",
    "Л": "L",
    "М": "M",
    "Н": "N",
    "О": "O",
    "П": "P",
    "Р": "R",
    "С": "S",
    "Т": "T",
    "У": "U",
    "Ф": "F",
    "Х": "CH",
    "Ц": "C",
    "Ч": "Č",
    "Ш": "Š",
    "Щ": "ŠČ",
    "Ъ": "",
    "Ы": "Y",
    "Ь": "",
    "Э": "E",
    "Ю": "JU",
    "Я": "JA"
}

def ru2cz(ru_word):
    result = []
    prev_ru_char = None
    for ru_char in ru_word:
        ru_char = ru_char.upper()
        
        if not ru_char.isalpha():
            cz_char = ru_char
        
        elif ru_char == "Е" and prev_ru_char in ["Д", "Т", "Н"]:
            cz_char = "Ě"
            
        elif ru_char == "Е" and prev_ru_char is None:
            cz_char = "JE"
            
        elif ru_char == "Е" and prev_ru_char in ["А", "О", "И", "У", "Е", "Ё", "Ю", "Я", "Э", "Ы", "Ь", "Ъ"]:
            cz_char = "JE"
            
        elif ru_char == "Ё" and prev_ru_char in ["Ж", "Ш", "Ч", "Щ"]:
            cz_char = "O"
            
        elif ru_char == "И" and prev_ru_char == "Ь":
            cz_char = "JI"
            
        elif ru_char == "Ё" and prev_ru_char in ["Д", "Т", "Н"]:
            result.pop()
            if prev_ru_char == "Д":
                result.append("Ď")
            elif prev_ru_char == "Т":
                result.append("Ť")
            elif prev_ru_char == "Н":
                result.append("Ň")
            cz_char = "O"
            
        elif ru_char == "Ь" and prev_ru_char in ["Д", "Т", "Н"]:
            result.pop()
            if prev_ru_char == "Д":
                result.append("Ď")
            elif prev_ru_char == "Т":
                result.append("Ť")
            elif prev_ru_char == "Н":
                result.append("Ň")
            cz_char = ""
            
        elif ru_char == "Ю" and prev_ru_char in ["Д", "Т", "Н"]:
            result.pop()
            if prev_ru_char == "Д":
                result.append("Ď")
            elif prev_ru_char == "Т":
                result.append("Ť")
            elif prev_ru_char == "Н":
                result.append("Ň")
            cz_char = "U"
            
        elif ru_char == "Я" and prev_ru_char in ["Д", "Т", "Н"]:
            result.pop()
            if prev_ru_char == "Д":
                result.append("Ď")
            elif prev_ru_char == "Т":
                result.append("Ť")
            elif prev_ru_char == "Н":
                result.append("Ň")
            cz_char = "A"
            
        else:
            cz_char = ru_to_cz [ru_char]
            
        result.append (cz_char)
        prev_ru_char = ru_char
        
    cz_word = "".join(result)
    if cz_word.upper().startswith("ALEKS"):
        cz_word = f"Alex{cz_word[5:]}"
    return cz_word.capitalize()
    
if __name__ == "__main__":
    word = input ("Co chces prepsat: ")
    while word != "exit":
        try:
            cz_word = ru2cz(word)
            print(f"Prepis slova '{word}' je '{cz_word}'")
        
        except KeyError:
            print (f"'{word}' neni platny vstup")
        
        word = input ("Co chces prepsat: ")
        
        
        
        
        
