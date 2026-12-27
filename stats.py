#generalna formuła do otwierania plików i zwracania ich zawartości
def get_book_text(filepath: str) ->str:
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

#tutaj piszemy formulę, któa policzy słowa. Zrobiłam błąd na początku, 
# bo len liczy wszystkie znaki i nie użyłam funkcji split, 
# która dzieli stringa po białych znakach 
def word_counts(tekst_1: str) -> int:
    slowa = tekst_1.split()
    num_words = len(slowa)
    return num_words

def slowniczek(tekst: str) -> dict:
    slownik: dict = {}
    tekst = tekst.lower()
    for litera in tekst:
        if litera in slownik:
            slownik[litera] += 1
        else:
            slownik[litera] = 1                   
    return slownik

def sort_on(litera: tuple[str, int]) -> int:
    return litera[1]

def chars_dict_to_sorted_list(slownik: dict[str, int]) -> list[tuple[str, int]]:
    lista_liter = []
    for litera in slownik:
        lista_liter.append((litera, slownik[litera]))
    lista_liter = sorted(lista_liter, reverse= True, key = sort_on)
    return lista_liter

def print_report(sciezka: str, liczby: int, lista_slow: list[tuple[str, int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sciezka}...")
    print("----------- Word Count ----------")
    print(f"Found {liczby} total words")
    print ("--------- Character Count -------")
    for litera in lista_slow:
        if str.isalpha(litera[0]) == True:
            print(f"{litera[0]}: {litera[1]}")
        continue
    print("============= END ===============")
    
    