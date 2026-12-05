#!/usr/bin/env bash
set -euo pipefail

# Build APK debug untuk satu brand. Nama flavor default tetap ISLAMIC.
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
FLAVOR="${1:-${ANDROID_FLAVOR:-islamic}}"
case "$FLAVOR" in
  islamic|islamic) CONFIG="$ROOT/app/google-services.json" ;;
  geturnet|alhikmahId|alhikmahEu) CONFIG="$ROOT/app/src/$FLAVOR/google-services.json" ;;
  *) echo "Flavor tidak dikenal: $FLAVOR" >&2; echo "Gunakan: islamic, geturnet, alhikmahId, alhikmahEu" >&2; exit 2 ;;
esac
if [[ ! -f "$CONFIG" ]]; then
  echo "Konfigurasi Firebase tidak ditemukan: $CONFIG" >&2
  echo "Unduh google-services.json untuk applicationId flavor ini dari Firebase Console." >&2
  exit 2
fi
capitalize() { printf '%s%s' "$(tr '[:lower:]' '[:upper:]' <<<"${1:0:1}")" "${1:1}"; }
TASK="assemble$(capitalize "$FLAVOR")Debug"
cd "$ROOT"
if [[ -x ./gradlew ]]; then exec ./gradlew ":app:$TASK"; fi
if command -v gradle >/dev/null 2>&1; then exec gradle ":app:$TASK"; fi
echo "Gradle tidak ditemukan. Pasang Gradle wrapper atau gunakan Android Studio." >&2
exit 127
