# Qardis na Androidzie (.apk)

Aplikacja działa jako PWA (strona dodana do pulpitu) **i** może być zbudowana jako plik `.apk`
(opakowanie w Capacitorze). Kod aplikacji jest wspólny: `app.js`, `core.js`, `index.html`.
Projekt Androida (`android/`) nie jest w repozytorium — powstaje przy każdym budowaniu
(`npx cap add android`) w GitHub Actions.

## Jednorazowa konfiguracja: klucz podpisujący

Wszystkie wersje `.apk` muszą być podpisane **tym samym** kluczem, inaczej Android nie pozwoli
zaktualizować aplikacji bez odinstalowania (i utraty danych).

1. Wygeneruj klucz (potrzebny JDK; keytool jest też w Android Studio w katalogu `jbr/bin`).
   Użyj jednego hasła zarówno do magazynu, jak i klucza:

   ```
   keytool -genkeypair -v -keystore qardis.jks -alias qardis -keyalg RSA -keysize 2048 -validity 10000
   ```

2. Zamień plik na base64:
   - Windows (PowerShell): `[Convert]::ToBase64String([IO.File]::ReadAllBytes("qardis.jks")) | Set-Clipboard`
   - Linux / macOS: `base64 -w0 qardis.jks`
3. W repozytorium: **Settings → Secrets and variables → Actions → New repository secret**
   i dodaj cztery sekrety:

   | Sekret | Wartość |
   |---|---|
   | `ANDROID_KEYSTORE_BASE64` | tekst z kroku 2 |
   | `ANDROID_KEYSTORE_PASSWORD` | hasło wybrane w kroku 1 |
   | `ANDROID_KEY_ALIAS` | `qardis` (alias z kroku 1) |
   | `ANDROID_KEY_PASSWORD` | to samo hasło |

4. **Zachowaj plik `qardis.jks` i hasło w bezpiecznym miejscu poza repozytorium** (np. menedżer
   haseł). Bez nich nie da się wydać aktualizacji zainstalowanej aplikacji. Nigdy nie commituj
   klucza (`.gitignore` blokuje `*.jks`).

## Wydanie nowej wersji

1. **Actions → Android APK → Run workflow**, wpisz numer wersji (np. `1.0.0`).
   (Workflow musi być na gałęzi domyślnej `main`, żeby pojawił się w zakładce Actions.)
2. Po kilku minutach plik `Qardis-1.0.0.apk` jest w **Releases** (tag `v1.0.0`).
   Link do najnowszej wersji: `https://github.com/k-d-s-z/Qardis/releases/latest`.
3. Numery wersji zwiększaj przy każdym wydaniu; wewnętrzny `versionCode` rośnie automatycznie
   (numer uruchomienia workflow).

Push na gałąź `capacitor-android` uruchamia tylko próbne budowanie (bez podpisu i bez wydania).
Bez ustawionych sekretów workflow także tylko sprawdza budowanie.

## Co działa inaczej niż w PWA

- Dane są w prywatnym magazynie aplikacji (WebView), nie w Chrome. Dane z PWA nie przenoszą się
  same — użyj kopii zapasowej (JSON) i „Przywróć z kopii zapasowej”.
- Eksporty (kopia JSON, CSV, PDF) otwierają systemowy arkusz udostępniania (Dysk, Pliki…),
  bo WebView nie obsługuje pobierania przez link.
- Service worker nie jest rejestrowany (pliki są w pakiecie). Aktualizacja = nowy `.apk`.
- Instalacja spoza Sklepu Play wymaga zgody w Androidzie i może wywołać ostrzeżenie Play Protect.

## Licencja

Kod jest na licencji AGPL-3.0. Rozpowszechniając `.apk` innym osobom, udostępniasz im źródła —
publiczne repozytorium to spełnia; link jest w notatce każdego wydania.
