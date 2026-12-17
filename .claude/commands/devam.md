---
description: MURIM oyununa bir devam bloğundan devam eder
argument-hint: <devam bloğu>
---

Oyuncu bir devam bloğu verdi:

$ARGUMENTS

1. Varsa `oyun/kart.md` ve `oyun/durum.md` dosyalarını oku. `oyun/npc_kamu/` altındaki kamu kartlarını oku.
2. Blok ile `oyun/durum.md` çelişirse bloğu esas al ve `oyun/durum.md` dosyasını bloğa göre güncelle. Dosyalar yoksa (yeni ortam) bloktan kur: kart özetini `oyun/kart.md`, durumu `oyun/durum.md` dosyasına yaz.
3. Blokta adı geçen ama kamu kartı olmayan bir ajan NPC varsa onu `npc-yaratici` ile yarat. Bloktaki bilgilerini `ZORUNLU` satırına aynen yaz.
4. Özet veya giriş paragrafı yazmadan, kalınan andan anlatıya devam et. CLAUDE.md kuralları geçerlidir.
