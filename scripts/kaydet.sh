#!/usr/bin/env bash
# Bulut oturumunda oyun durumunu commit edip oturumun dalina iter.
# Yerel CLI'da dosyalar zaten diskte durdugu icin bir sey yapmaz.
set -uo pipefail
cd "$(dirname "$0")/.."
if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  echo "Yerel oturum: kayit gerekmiyor."
  exit 0
fi
git add -f oyun npc arsiv 2>/dev/null
if git diff --cached --quiet; then
  echo "Degisiklik yok."
  exit 0
fi
git commit -q -m "Oyun kaydi: $(date '+%Y-%m-%d %H:%M')"
dal="$(git rev-parse --abbrev-ref HEAD)"
for bekle in 2 4 8 16; do
  git push -q -u origin "$dal" && { echo "Kaydedildi ($dal)."; exit 0; }
  sleep "$bekle"
done
echo "Commit yapildi ama push basarisiz; bir sonraki kayitta tekrar denenecek."
