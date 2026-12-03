import json
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

NAGLOWKI = {"User-Agent": "AgentAI-Lekcja/1.0 (projekt szkolny)"}


def pobierz(adres: str) -> bytes:
    zapytanie = urllib.request.Request(adres, headers=NAGLOWKI)
    with urllib.request.urlopen(zapytanie, timeout=10) as odpowiedz:
        return odpowiedz.read()


def szukaj_w_wikipedii(haslo: str) -> str:
    """Szuka hasła w polskiej Wikipedii i zwraca początek najlepiej pasującego artykułu z linkiem. Przydatne do wiedzy o ludziach, miejscach, historii i nauce."""
    print(f"   [agent używa narzędzia: Wikipedia -> {haslo}]")
    parametry = urllib.parse.urlencode({
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrsearch": haslo,
        "gsrlimit": 1,
        "prop": "extracts|info",
        "exintro": 1,
        "explaintext": 1,
        "inprop": "url",
        "redirects": 1,
    })
    try:
        dane = json.loads(pobierz(f"https://pl.wikipedia.org/w/api.php?{parametry}"))
    except Exception as blad:
        return f"Błąd połączenia z Wikipedią: {blad}"
    strony = dane.get("query", {}).get("pages", {})
    if not strony:
        return f"Nie znaleziono w Wikipedii: {haslo}"
    strona = next(iter(strony.values()))
    tekst = strona.get("extract", "").strip()[:2000]
    return f"{strona['title']}\n{tekst}\nŹródło: {strona['fullurl']}"


def szukaj_w_duckduckgo(zapytanie: str) -> str:
    """Pyta wyszukiwarkę DuckDuckGo o szybką odpowiedź: krótki opis hasła i powiązane tematy z linkami. Nie zwraca najnowszych wiadomości."""
    print(f"   [agent używa narzędzia: DuckDuckGo -> {zapytanie}]")
    parametry = urllib.parse.urlencode({
        "q": zapytanie,
        "format": "json",
        "no_html": 1,
        "skip_disambig": 1,
        "kl": "pl-pl",
    })
    try:
        dane = json.loads(pobierz(f"https://api.duckduckgo.com/?{parametry}"))
    except Exception as blad:
        return f"Błąd połączenia z DuckDuckGo: {blad}"
    wynik = []
    if isinstance(dane.get("Answer"), str) and dane["Answer"]:
        wynik.append(f"Odpowiedź: {dane['Answer']}")
    if dane.get("AbstractText"):
        wynik.append(f"{dane.get('Heading', '')}\n{dane['AbstractText']}\nŹródło: {dane.get('AbstractURL', '')}")
    powiazane = [temat for temat in dane.get("RelatedTopics", []) if "Text" in temat][:5]
    if powiazane:
        wynik.append("Powiązane tematy:\n" + "\n".join(f"- {temat['Text']} ({temat['FirstURL']})" for temat in powiazane))
    return "\n\n".join(wynik) or f"DuckDuckGo nie ma szybkiej odpowiedzi dla: {zapytanie}"


def szukaj_wiadomosci(temat: str) -> str:
    """Szuka najnowszych wiadomości na dany temat w Google News i zwraca 5 najświeższych nagłówków z datą i linkiem. Przydatne do aktualnych wydarzeń."""
    print(f"   [agent używa narzędzia: wiadomości -> {temat}]")
    parametry = urllib.parse.urlencode({"q": temat, "hl": "pl", "gl": "PL", "ceid": "PL:pl"})
    try:
        kanal = ET.fromstring(pobierz(f"https://news.google.com/rss/search?{parametry}"))
    except Exception as blad:
        return f"Błąd pobierania wiadomości: {blad}"
    artykuly = sorted(
        kanal.findall(".//item"),
        key=lambda artykul: parsedate_to_datetime(artykul.findtext("pubDate", "Thu, 01 Jan 1970 00:00:00 GMT")),
        reverse=True,
    )[:5]
    if not artykuly:
        return f"Brak wiadomości na temat: {temat}"
    return "\n\n".join(
        f"{numer}. {artykul.findtext('title')}\n"
        f"{parsedate_to_datetime(artykul.findtext('pubDate')).strftime('%d.%m.%Y')}\n"
        f"{artykul.findtext('link')}"
        for numer, artykul in enumerate(artykuly, 1)
    )


NARZEDZIA_INTERNET = [szukaj_w_wikipedii, szukaj_w_duckduckgo, szukaj_wiadomosci]
