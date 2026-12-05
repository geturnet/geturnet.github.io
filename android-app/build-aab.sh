#!/usr/bin/env bash
set -euo pipefail

# Build AAB release bertanda tangan untuk satu brand.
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
if [[ -z "${KEYSTORE_FILE:-}" && ! -f "$ROOT/keystore.properties" ]]; then
  echo "Signing release belum dikonfigurasi." >&2
  echo "Atur KEYSTORE_FILE, KEYSTORE_PASSWORD, KEY_ALIAS, KEY_PASSWORD atau buat android-app/keystore.properties lokal." >&2
  exit 2
fi
capitalize() { printf '%s%s' "$(tr '[:lower:]' '[:upper:]' <<<"${1:0:1}")" "${1:1}"; }
TASK="bundle$(capitalize "$FLAVOR")Release"
cd "$ROOT"
if [[ -x ./gradlew ]]; then exec ./gradlew ":app:$TASK"; fi
if command -v gradle >/dev/null 2>&1; then exec gradle ":app:$TASK"; fi
echo "Gradle tidak ditemukan. Pasang Gradle wrapper atau gunakan Android Studio." >&2
exit 127
