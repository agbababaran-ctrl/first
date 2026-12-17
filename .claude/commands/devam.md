---
description: MURIM oyununa bir DURUM bloğundan devam eder
argument-hint: <DURUM bloğu>
---

Oyuncu bir devam bloğu verdi (`murim_gm.md` 7 ve 7.1):

$ARGUMENTS

1. Bloğu gizli defter olarak kabul et ve `oyun/durum.md` dosyasına aynen yaz.
   - Bloğa yazılmayan hiçbir şey hatırlanmış sayılmaz; eksik olanı evren kurallarına uygun doldur.
   - `oyun/kart.md` yoksa karakter satırından bir kart özeti kur.
2. `oyun/npc_kamu/` altındaki kamu kartlarını oku.
3. Bloğun `bilenler` satırındaki her NPC için:
   - Kamu kartı varsa NPC kendi hafızasıyla sürer.
   - Kamu kartı yoksa `npc-yaratici` ile yeniden yarat. Bloktaki satırını `ZORUNLU` olarak aynen ver.
4. Tek satırlık bir onay yaz ve oradan anlatıya devam et.
