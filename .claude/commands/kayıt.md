---
description: Gizli defteri DURUM bloğu olarak döker (yeni sohbete taşımak için)
---

`murim_gm.md` 7 `/kayıt` ve 7.1 geçerlidir.

1. `oyun/durum.md` dosyasını son duruma getir ve budama kuralını uygula. Ardından `bash scripts/kaydet.sh` çalıştır.
2. Defteri tek bir kod bloğu olarak ver.
   - İlk satır `/devam DURUM` olsun; oyuncu bloğu yeni sohbete aynen yapıştıracak.
   - `kaydet.sh` "Kaydedildi (<dal>)" yazdıysa (bulut oturumu), ikinci satıra `kayıt dalı: <dal>` ekle. Yeni sohbet ajan NPC'lerin hafızasını oradan geri getirir.
   - Biçim 7.1'dekidir. Ajan NPC'lerin `bilenler` satırına id'lerini yaz.
   - Ajan NPC'lerin gizli künyesi ve hafızası bloğa girmez; zaten bilmiyorsun.
3. Bloğun dışında bir şey yazma. Sonraki tepkide anlatı kaldığı yerden sürer.
