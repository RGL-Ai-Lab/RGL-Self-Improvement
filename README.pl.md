![RGL Self-Improvement](docs/banner.svg)

# RGL Self-Improvement
[English](README.md) · [Licencja MIT](LICENSE)

Kalibracja prognoz binarnych na podstawie odrębnych dowodów. Bez samodzielnego wdrażania zmian.

![Schemat działania](docs/flow.svg)

Python 3.9+, bez dodatkowych bibliotek.

    git clone https://github.com/RGL-Ai-Lab/RGL-Self-Improvement.git
    cd RGL-Self-Improvement
    python3 learning.py examples/decisions.json --now 180

Przykład syntetyczny, z ustalonym czasem dla powtarzalności. Dla rzeczywistych danych pomiń --now. Schemat danych w examples i testach.

## Ograniczenia

Biblioteka offline sprawdza powiązania SHA-256 i chronologię, wyłącza wyniki spóźnione i nierozstrzygnięte ze wskaźnika Brier. Hash nie dowodzi prawdziwości ani niezależnego autorstwa. Mała próba jest opisowa.

    python3 -m unittest -v

Wersja 0.1.0 — samodzielny moduł, nie prywatna infrastruktura RGL.
