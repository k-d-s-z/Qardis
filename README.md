# Qardis 🫀

**Qardis** to aplikacja do zapisywania ciśnienia krwi, tętna i wagi, nastawiona na prywatność i działanie offline. Działa jako aplikacja webowa (PWA) w przeglądarce oraz jako aplikacja na Androida (`.apk`). Wszystkie dane zostają wyłącznie na Twoim urządzeniu.

🌍 **Języki:** [English](README.md) · Polski

🔗 **Aplikacja online (PWA):** [https://k-d-s-z.github.io/Qardis/](https://k-d-s-z.github.io/Qardis/)  
📦 **Aplikacja na Androida (.apk):** [Najnowsze wydanie](https://github.com/k-d-s-z/Qardis/releases/latest)

---

## ✨ Funkcje

- 📱 **PWA i aplikacja na Androida:** Zainstalujesz ją z przeglądarki na telefonie i komputerze albo użyjesz pliku `.apk` na Androidzie. Działa w pełni offline.
- 🔒 **Prywatność przede wszystkim:** Wszystkie wpisy są zapisane lokalnie na urządzeniu (w pamięci przeglądarki w PWA, w prywatnej pamięci aplikacji w wersji na Androida). Bez serwerów, śledzenia i konta.
- 📊 **Trendy i wykresy:** Interaktywne wykresy i podsumowania liczbowe (średnie, minimum/maksimum) dla wybranych okresów (7 dni, 30 dni, 3 miesiące lub cały czas).
- 🗂️ **Archiwum:** Wpisy starsze niż 9 miesięcy można przenieść do osobnego lokalnego archiwum, żeby lista i wykresy działały szybko i były czytelne.
- 📑 **Eksport i wydruk:**
  - Eksport danych do **CSV** (do Excela/LibreOffice).
  - Tworzenie i zapis **raportów PDF** bezpośrednio na urządzeniu.
  - Widok do wydruku na wizytę u lekarza.
- 💾 **Pełna kopia zapasowa i import:** Kopia lub przeniesienie danych (razem z ustawieniami i archiwum) przez pliki JSON.
- 🛟 **Ochrona przed utratą danych:**
  - Druga kopia danych jest trzymana w IndexedDB. Jeśli aplikacja uruchomi się pusta, a ta kopia istnieje, zaproponuje jej przywrócenie.
  - Po każdym nowym pomiarze przycisk **Zapisz kopię** otwiera arkusz udostępniania (Dysk, Pliki…) z gotowym plikiem JSON.
  - Na pustym ekranie jest przycisk **Przywróć z kopii zapasowej**.
  - Przypomnienie o kopii pojawia się po 30 dniach lub 20 nowych pomiarach.
- 🌐 **Języki i motywy:** Polski i angielski, motyw jasny i ciemny oraz regulowany rozmiar czcionki.

---

## 🛠️ Technologie

- Czysty **HTML5**, **CSS3** i **Vanilla JavaScript** (ES6+).
- Własny moduł PDF oparty na Canvas i generator wykresów SVG.
- Aplikacja webowa nie używa frameworków ani zewnętrznych zależności.
- Wersja na Androida opakowuje ten sam kod w [Capacitor](https://capacitorjs.com/) (używany tylko przy budowaniu pliku `.apk`).

---

## 🚀 Użycie

### W przeglądarce (PWA)

Otwórz 👉 **[https://k-d-s-z.github.io/Qardis/](https://k-d-s-z.github.io/Qardis/)** i, jeśli chcesz, dodaj aplikację do ekranu głównego. Aktualizacje przychodzą same, a gdy nowa wersja jest gotowa, aplikacja pokazuje komunikat „Dostępna nowa wersja” z przyciskiem **Odśwież**.

### Aplikacja na Androida (.apk)

1. Otwórz [najnowsze wydanie](https://github.com/k-d-s-z/Qardis/releases/latest) na telefonie i pobierz plik `Qardis-X.Y.Z.apk`.
2. Otwórz plik i zezwól na instalację z tego źródła. Android może poprosić o potwierdzenie, a Play Protect pokazać ostrzeżenie. To normalne dla aplikacji instalowanych spoza Sklepu Play.
3. **Aktualizacja:** zainstaluj nowy plik `.apk` na wierzchu starego. Dane zostają, bo każda wersja jest podpisana tym samym kluczem. **Nie** odinstalowuj wcześniej aplikacji.
4. **Przejście z PWA:** dane nie przenoszą się same. W PWA zapisz kopię JSON, a w aplikacji na Androida użyj **Przywróć z kopii zapasowej** i wskaż ten plik.

W wersji `.apk` nie ma automatycznych aktualizacji: nowa wersja to pobranie i instalacja nowego pliku.

Szczegóły (budowanie własnego `.apk`, klucz podpisujący, publikowanie wydań): [ANDROID.md](ANDROID.md).

---

## 🔐 Twoje dane i kopie zapasowe

Qardis nie ma chmury ani kont, więc nikt poza Tobą nie ma dostępu do Twoich danych i nikt inny nie może ich dla Ciebie odzyskać.

- Dane mogą zniknąć po odinstalowaniu aplikacji, wyczyszczeniu jej danych, zgubieniu lub zresetowaniu telefonu albo (na niektórych urządzeniach) po czyszczeniu nieużywanych aplikacji przez system.
- Zapisuj kopię **regularnie** (np. raz w tygodniu, jeśli mierzysz codziennie) i zawsze **przed** zmianą telefonu, resetem, odinstalowaniem lub większą aktualizacją. Trzymaj plik poza telefonem, np. na Dysku Google.
- Kopie zawierają dane zdrowotne. Przechowuj je w miejscu dostępnym tylko dla Ciebie.

---

## 💻 Uruchomienie lokalne

1. Sklonuj lub pobierz repozytorium:
   ```bash
   git clone https://github.com/k-d-s-z/Qardis.git
   cd Qardis
   ```
2. Uruchom dowolny prosty serwer statyczny (service worker wymaga `http://localhost` lub HTTPS):
   ```bash
   python3 -m http.server 8000
   ```
3. Otwórz `http://localhost:8000/` w przeglądarce.

Testy jednostkowe: otwórz `tests.html` w przeglądarce.

---

## 📄 Licencja

Qardis jest udostępniany na licencji **GNU Affero General Public License v3.0** (zob. [LICENSE](LICENSE)). Jeśli rozpowszechniasz aplikację (w tym plik `.apk`), musisz udostępnić odpowiadający jej kod źródłowy na tej samej licencji.
