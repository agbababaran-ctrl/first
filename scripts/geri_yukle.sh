#!/usr/bin/env bash
# Bulut oturumunda: onceki sohbetin kayit dalindan oyun durumunu (oyun/, npc/) geri getirir.
# Kullanim: bash scripts/geri_yukle.sh <kayit dali>
set -uo pipefail
cd "$(dirname "$0")/.."
dal="${1:-}"
case "$dal" in
  claude/*) ;;
  *) echo "Gecersiz dal: '$dal' (claude/ ile baslamali)."; exit 1 ;;
esac
for bekle in 0 2 4 8; do
  sleep "$bekle"
  git fetch -q origin "$dal" && break
done || { echo "Dal alinamadi: $dal"; exit 1; }
getirilen=""
for klasor in oyun npc; do
  if git cat-file -e "FETCH_HEAD:$klasor" 2>/dev/null; then
    git checkout FETCH_HEAD -- "$klasor" && git reset -q -- "$klasor"
    getirilen="$getirilen $klasor/"
  fi
done
rm -rf .claude/hooks/.baglar
if [ -z "$getirilen" ]; then
  echo "Bu dalda oyun kaydi yok: $dal"
  exit 1
fi
echo "Geri getirildi:$getirilen ($dal)"
