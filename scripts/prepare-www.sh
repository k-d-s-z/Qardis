#!/usr/bin/env bash
# Kopiuje pliki aplikacji do www/ (webDir Capacitora). Bez sw.js i plikow testowych:
# w apce natywnej wszystko jest w pakiecie .apk.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf www
mkdir www
cp index.html app.js core.js style.css manifest.webmanifest \
   icon-192.png icon-512.png icon-maskable-512.png apple-touch-icon.png www/
echo "www/ gotowe:"
ls -1 www
