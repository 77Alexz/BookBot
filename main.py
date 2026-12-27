import sys
from stats import get_book_text, word_counts, slowniczek, chars_dict_to_sorted_list, print_report 

#tutaj mamy formułę, która nie przyjmuje żadnych argumentów,
# ale wykonuje wszystkie inne i daje ich efekt.
# ma z góry podaną ściezkę do frankensteina 
# a później wywołuje liczenie słów. 

def main():
    if len(sys.argv) <2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        sciezka = sys.argv[1]
        tekst = get_book_text(sciezka)
        liczba = word_counts(tekst)
        slownik = slowniczek(tekst)
        ulozona_lista = chars_dict_to_sorted_list(slownik)
        printed_report = print_report(sciezka, liczba, ulozona_lista)
    return printed_report

main()
