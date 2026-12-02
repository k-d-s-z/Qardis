<a id="en"></a>

# Qardis 🫀

**Qardis** is a privacy-focused, offline-first app for tracking blood pressure, pulse and weight. It runs as a Progressive Web App (PWA) in your browser and as an Android app (`.apk`). All your data stays strictly on your device.

🌍 **Languages:** English · [Polski](#pl)

🔗 **Live app (PWA):** [https://k-d-s-z.github.io/Qardis/](https://k-d-s-z.github.io/Qardis/)  
📦 **Android app (.apk):** [Latest release](https://github.com/k-d-s-z/Qardis/releases/latest)

---

## ✨ Features

- 📱 **PWA and Android app:** Install it from the browser on mobile and desktop, or use the `.apk` on Android. Works completely offline.
- 🔒 **Privacy-first:** All records are stored locally on your device (browser storage in the PWA, the app's private storage in the Android app). No servers, no tracking, no account required.
- 📊 **Trends & visualizations:** Interactive charts and numerical summaries (averages, min/max) for custom time ranges (7 days, 30 days, 3 months, or all time).
- 🗂️ **Archive system:** Move entries older than 9 months to a separate local archive to keep the main list and charts fast and clean.
- 📑 **Export & print:**
  - Export data to **CSV** (compatible with Excel/LibreOffice).
  - Generate and save **PDF reports** directly on your device.
  - Print-friendly view for doctor's appointments.
- 💾 **Full backup & import:** Back up or migrate your data (including app settings and archived records) via JSON files.
- 🛟 **Data-loss protection:**
  - A second copy of your data is kept in IndexedDB. If the app starts empty but that copy exists, it offers to restore it.
  - After every new measurement, a **Save backup** button opens the share sheet (Drive, Files, …) with a ready JSON file.
  - On the empty screen there is a **Restore from backup** button.
  - A backup reminder appears after 30 days or 20 new measurements.
- 🌐 **Multi-language & themes:** English and Polish, dark/light themes and adjustable font size.

---

## 🛠️ Built With

- Plain **HTML5**, **CSS3** and **Vanilla JavaScript** (ES6+).
- Custom Canvas-based PDF renderer and SVG chart generator.
- The web app has no frameworks and no third-party dependencies.
- The Android build wraps the same code with [Capacitor](https://capacitorjs.com/) (used only when building the `.apk`).

---

## 🚀 Usage

### In the browser (PWA)

Open 👉 **[https://k-d-s-z.github.io/Qardis/](https://k-d-s-z.github.io/Qardis/)** and, if you like, add it to your home screen. Updates arrive automatically; when a new version is ready, the app shows a "new version available" message with a **Reload** button.

### Android app (.apk)

1. Open the [latest release](https://github.com/k-d-s-z/Qardis/releases/latest) on your phone and download `Qardis-X.Y.Z.apk`.
2. Open the file and allow installation from that source. Android may ask for confirmation, and Play Protect may show a warning. This is normal for apps installed outside the Play Store.
3. **Updating:** install the new `.apk` over the old one. Your data stays, because every version is signed with the same key. Do **not** uninstall the app first.
4. **Moving from the PWA:** data does not transfer automatically. In the PWA, save a JSON backup; in the Android app, use **Restore from backup** and pick that file.

There is no automatic update in the `.apk`: a new version means downloading and installing a new file.

More details (building your own `.apk`, signing key, publishing releases): [ANDROID.md](ANDROID.md).

---

## 🔐 Your data and backups

Qardis has no cloud and no account, so nobody but you has access to your data, and nobody else can recover it for you.

- Data can be lost if you uninstall the app, clear its data, lose or reset your phone, or (on some devices) if the system cleans up unused apps.
- Save a backup **regularly** (for example weekly if you measure daily) and always **before** changing phones, resetting, uninstalling or installing a major update. Store the file outside the phone, for example on Google Drive.
- Backups contain health data. Keep them somewhere only you can access.

---

## 💻 Local setup

1. Clone or download this repository:
   ```bash
   git clone https://github.com/k-d-s-z/Qardis.git
   cd Qardis
   ```
2. Serve the folder with any static server (the service worker needs `http://localhost` or HTTPS):
   ```bash
   python3 -m http.server 8000
   ```
3. Open `http://localhost:8000/` in your browser.

Unit tests: open `tests.html` in the browser.

---

## 📄 License

Qardis is released under the **GNU Affero General Public License v3.0** (see [LICENSE](LICENSE)). If you distribute the app (including the `.apk`), you must make the corresponding source code available under the same license.

---

<a id="pl"></a>

# Qardis 🫀 — wersja polska

**Qardis** to aplikacja do zapisywania ciśnienia krwi, tętna i wagi, nastawiona na prywatność i działanie offline. Działa jako aplikacja webowa (PWA) w przeglądarce oraz jako aplikacja na Androida (`.apk`). Wszystkie dane zostają wyłącznie na Twoim urządzeniu.

🌍 **Języki:** [English](#en) · Polski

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
