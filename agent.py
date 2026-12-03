import os
import random
from datetime import datetime
from pathlib import Path

from google import genai
from google.genai import errors, types

from narzedzia_internet import NARZEDZIA_INTERNET

MODEL = "gemini-flash-latest"
FOLDER = Path(__file__).parent
PLIK_KLUCZA = FOLDER / "klucz.txt"
PLIK_NOTATEK = FOLDER / "notatki.txt"

INSTRUKCJA = (
    "Jesteś pomocnym agentem AI pokazywanym na lekcji w szkole. "
    "Odpowiadaj po polsku, krótko i prosto. "
    "Masz narzędzia i używaj ich zawsze, gdy pomogą: do liczenia kalkulatora, "
    "do daty i godziny zegara, do rzutów kostką kostki, a do notatek narzędzi notatek. "
    "Do wiedzy o świecie używaj Wikipedii albo DuckDuckGo, a do aktualnych wydarzeń narzędzia wiadomości. "
    "Gdy korzystasz z internetu, podaj na końcu link do źródła."
)


def jaka_jest_data_i_godzina() -> str:
    """Zwraca dzisiejszą datę i aktualną godzinę."""
    print("   [agent używa narzędzia: zegar]")
    return datetime.now().strftime("%d.%m.%Y, godzina %H:%M")


def kalkulator(dzialanie: str) -> str:
    """Liczy działanie matematyczne, np. '12 * (3 + 4)'. Obsługuje + - * / % i nawiasy."""
    print(f"   [agent używa narzędzia: kalkulator -> {dzialanie}]")
    if not set(dzialanie) <= set("0123456789+-*/%.() ") or "**" in dzialanie:
        return "Błąd: kalkulator obsługuje tylko liczby, + - * / % i nawiasy."
    try:
        return str(eval(dzialanie, {"__builtins__": {}}))
    except Exception as blad:
        return f"Błąd: {blad}"


def rzuc_kostka(ile_scianek: int) -> str:
    """Rzuca kostką o podanej liczbie ścianek (zwykła kostka ma 6) i zwraca wynik."""
    print(f"   [agent używa narzędzia: kostka k{ile_scianek}]")
    return str(random.randint(1, max(2, ile_scianek)))


def zapisz_notatke(tresc: str) -> str:
    """Zapisuje notatkę do pliku, żeby agent pamiętał ją na później."""
    print("   [agent używa narzędzia: zapisz notatkę]")
    with open(PLIK_NOTATEK, "a", encoding="utf-8") as plik:
        plik.write(tresc + "\n")
    return "Zapisano."


def przeczytaj_notatki() -> str:
    """Zwraca wszystkie zapisane wcześniej notatki."""
    print("   [agent używa narzędzia: czytaj notatki]")
    if not PLIK_NOTATEK.exists():
        return "Brak notatek."
    return PLIK_NOTATEK.read_text(encoding="utf-8") or "Brak notatek."


NARZEDZIA = [
    jaka_jest_data_i_godzina,
    kalkulator,
    rzuc_kostka,
    zapisz_notatke,
    przeczytaj_notatki,
    *NARZEDZIA_INTERNET,
]


def wczytaj_klucz() -> str:
    klucz = os.environ.get("GEMINI_API_KEY", "").strip()
    if not klucz and PLIK_KLUCZA.exists():
        klucz = PLIK_KLUCZA.read_text(encoding="utf-8").strip()
    if not klucz:
        print("Potrzebny jest klucz API Gemini (darmowy).")
        print("Weź go tutaj: https://aistudio.google.com/apikey")
        while not klucz:
            klucz = input("Wklej klucz i naciśnij Enter: ").strip()
        PLIK_KLUCZA.write_text(klucz, encoding="utf-8")
        print("Zapisano klucz w pliku klucz.txt, następnym razem nie trzeba go wklejać.\n")
    return klucz


def main():
    klient = genai.Client(api_key=wczytaj_klucz())
    czat = klient.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(system_instruction=INSTRUKCJA, tools=NARZEDZIA),
    )

    print("=" * 50)
    print(" Agent AI (Gemini) - napisz pytanie, 'koniec' kończy")
    print("=" * 50)

    while True:
        try:
            pytanie = input("\nTy: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not pytanie:
            continue
        if pytanie.lower() in ("koniec", "exit", "quit"):
            break

        try:
            odpowiedz = czat.send_message(pytanie)
            print("\nAgent:", odpowiedz.text or "(brak odpowiedzi)")
        except errors.APIError as blad:
            if blad.code in (401, 403) or "API key" in str(blad.message):
                PLIK_KLUCZA.unlink(missing_ok=True)
                print("\nKlucz API nie działa. Usunięto klucz.txt - uruchom program jeszcze raz i wklej poprawny klucz.")
                break
            elif blad.code == 429:
                print("\nZa dużo pytań naraz (limit darmowego klucza). Odczekaj chwilę i spróbuj znowu.")
            else:
                print(f"\nBłąd Gemini ({blad.code}): {blad.message}")
        except Exception as blad:
            print(f"\nCoś poszło nie tak: {blad}")

    print("\nDo zobaczenia!")


if __name__ == "__main__":
    main()
