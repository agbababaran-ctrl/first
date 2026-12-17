#!/usr/bin/env bash
# Eski oyunu arsiv/ altina tasir ve bos bir oyun klasoru kurar.
set -euo pipefail
cd "$(dirname "$0")/.."
if [ -s oyun/durum.md ] || [ -n "$(ls -A npc 2>/dev/null)" ]; then
  hedef="arsiv/$(date +%Y%m%d-%H%M%S)"
  mkdir -p "$hedef"
  [ -d oyun ] && mv oyun "$hedef/oyun"
  [ -d npc ] && mv npc "$hedef/npc"
  echo "Eski oyun $hedef altina tasindi."
fi
mkdir -p oyun/npc_kamu npc
rm -rf .claude/hooks/.baglar
echo "Yeni oyun hazir."
