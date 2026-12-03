# Agent AI z Gemini (projekt na lekcję)

Prosty agent sztucznej inteligencji, z którym rozmawiasz w konsoli.
Pod spodem działa model **Gemini** od Google.

## Co to jest agent AI?

Zwykły chatbot umie tylko **mówić**. Agent AI umie też **działać**: ma narzędzia
i **sam decyduje**, kiedy któregoś użyć.

> **Agent = model językowy (mózg) + narzędzia (ręce)**

Nasz agent ma 8 narzędzi:

| Narzędzie | Co robi |
|---|---|
| zegar | sprawdza datę i godzinę (sam model tego nie wie!) |
| kalkulator | liczy dokładnie (modele językowe często mylą się w rachunkach) |
| kostka | rzuca kostką do gry |
| zapisz notatkę | zapisuje coś do pliku `notatki.txt` |
| czytaj notatki | odczytuje zapisane notatki (pamięć agenta) |
| Wikipedia | szuka hasła w polskiej Wikipedii |
| DuckDuckGo | pyta wyszukiwarkę DuckDuckGo o szybką odpowiedź i powiązane tematy |
| wiadomości | pobiera najnowsze wiadomości na dany temat z Google News |

## Jak to działa

```
 Ty piszesz pytanie
        |
        v
   Gemini myśli  ---->  "Potrzebuję narzędzia?"
        ^                  |            |
        |                 TAK          NIE
        |                  v            v
   wynik narzędzia <--  narzędzie   odpowiedź dla Ciebie
```

Gdy agent używa narzędzia, w konsoli widać linijkę
`[agent używa narzędzia: ...]`. Dzięki temu widać, co agent postanowił zrobić.

## Jak uruchomić (4 kroki)

0. **Pobierz projekt:** na górze tej strony kliknij zielony przycisk **Code** →
   **Download ZIP** i rozpakuj. Możesz też użyć `git clone`.
1. **Klucz API:** wejdź na https://aistudio.google.com/apikey, zaloguj się kontem
   Google, kliknij **Create API key** i skopiuj klucz. Jest darmowy.
2. **Uruchom:**
   - Windows: kliknij dwa razy `start.bat`
   - Linux / Mac: w terminalu `sh start.sh`
3. Za pierwszym razem program poprosi o klucz. Wklej go i naciśnij Enter.

Potrzebny jest Python 3.10 lub nowszy (https://www.python.org/downloads/,
przy instalacji zaznacz **Add python.exe to PATH**). Pierwsze uruchomienie
trwa chwilę, bo program sam instaluje potrzebną bibliotekę.
Narzędzia Wikipedia, DuckDuckGo i wiadomości potrzebują internetu.

## Co pokazać na lekcji

Wpisz po kolei:

1. `Która jest godzina?` → agent używa **zegara**
2. `Ile to 1234 * 5678?` → agent używa **kalkulatora**
3. `Rzuć dwiema kostkami i dodaj wyniki` → agent sam łączy **kilka narzędzi**
4. `Zapamiętaj, że sprawdzian z matmy jest w piątek` → **zapisuje notatkę**
5. `Co mam w notatkach?` → **czyta notatki**
6. `Kim był Mikołaj Kopernik?` → szuka w **Wikipedii**
7. `Sprawdź w DuckDuckGo, kim jest Elon Musk` → pyta **DuckDuckGo**
8. `Jakie są najnowsze wiadomości o sztucznej inteligencji?` → pobiera **wiadomości**
9. `Opowiedz krótki dowcip` → tu żadne narzędzie nie jest potrzebne, odpowiada sam model

Aby zakończyć, wpisz `koniec`.

## Pliki

- `agent.py`: główny program agenta i podstawowe narzędzia
- `narzedzia_internet.py`: narzędzia do Wikipedii, DuckDuckGo i wiadomości
- `start.bat` / `start.sh`: uruchamiają program jednym kliknięciem
- `requirements.txt`: potrzebna biblioteka (`google-genai`)
- `klucz.txt`: tworzy się sam, trzyma Twój klucz API
- `notatki.txt`: tworzy się sam, trzyma notatki agenta

## Uwaga

`klucz.txt` to Twój **prywatny** klucz. Nie wysyłaj go nikomu.
Plik jest w `.gitignore`, więc nie trafi na GitHuba. Jeśli wysyłasz komuś
folder projektu (np. ZIP-em), najpierw usuń z niego `klucz.txt`.
