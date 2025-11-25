# File Processor CLI

Proste narzędzie w Pythonie do przetwarzania plików tekstowych z poziomu wiersza poleceń (CLI).  
Pozwala m.in. zliczać słowa, unikalne słowa, linie i znaki w pliku.

Projekt powstał jako mini–projekt w ramach nauki Pythona (Faza 1 – Tydzień 3: narzędzia programisty, testy, logging, CLI).

---

## 📁 Struktura projektu

```text
project_root/
├── cli.py                # Główny interfejs CLI (argparse + logging)
├── processor.py          # Logika przetwarzania tekstu
├── logs/
│   └── app.log           # Plik z logami działania aplikacji
├── tests/
│   ├── test_processor.py # Testy jednostkowe (pytest)
│   └── sample.txt        # Przykładowy plik tekstowy do testów
└── README.md             # Dokumentacja projektu
