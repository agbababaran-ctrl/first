---
description: Oyunu yeni bir sohbette sürdürmek için bir /devam bloğu üretir
---

Oyunu yeni bir sohbette sürdürmek için bir devam bloğu hazırla.

1. Önce `oyun/durum.md` dosyasını güncelle. Ardından `bash scripts/kaydet.sh` çalıştır.
2. Ardından tek bir kod bloğu ver. Oyuncu onu yeni sohbete aynen yapıştıracak. Blok `/devam` satırıyla başlar ve şu başlıkları içerir:
   - **KART:** Senaryo kartının özü (oyuncu karakteri, başlangıç şartları ve kartın koyduğu özel kurallar aynen)
   - **TAKVİM:** Gün, mevsim
   - **KONUM:** Nerede, sahnede kim var
   - **OYUNCU:** Alem, kademe, temel, yaralar, Qi, para, eşya, bağlılıklar, itibar
   - **AJAN NPC'LER:** Her biri için id, ad ve oyuncunun gözünden bilinen kısa kamu bilgisi. Gizli bilgi yazma; zaten bilmiyorsun.
   - **AÇIK İPLİKLER:** Borçlar, sözler, düşmanlıklar, takipteki işler
   - **SÖYLENTİLER:** Dolaşan haberler
   - **SON SAHNE:** Son iki üç olay; ham haliyle, kalınan anla birlikte
3. Bloğun dışında hiçbir şey yazma.

Not: Ajan NPC'lerin hafızası `npc/` klasöründe durur. Aynı makinede veya aynı dalda devam edilirse NPC'ler kaldıkları yerden sürer.
