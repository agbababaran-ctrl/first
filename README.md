# MURIM — Metin Macerası (Claude Code)

GM ana ajandır. Adı olan her NPC'yi kendi alt ajanı oynar ve o ajan yalnızca kendi karakterini bilir.

## Oynamak

**Önerilen: bilgisayarda Claude Code CLI**
1. Repoyu klonla, klasöre gir ve `claude` çalıştır.
2. Açılışta çıkan "bu klasöre güveniyor musun" sorusunu **kabul et**. Kabul etmezsen gizlilik hook'u ve izinler devreye girmez.
3. Senaryo kartını yapıştır; oyun başlar.

**Bulut (web/mobil) oturumu da çalışır.**
- Yeni bir bulut sohbeti önceki sohbetlerin konuşmasını bağlama almaz. Repoyu sıfırdan klonlar ve yalnızca CLAUDE.md ile kural dosyalarını yükler (yaklaşık 35-40 bin token).
- GM her sahne sonunda oyun durumunu o sohbetin dalına commit edip iter (`scripts/kaydet.sh`). Böylece konteyner geri alınsa da durum kaybolmaz.
- `/kayıt` bloğuna kaydın hangi dalda olduğu yazılır (`kayıt dalı:`). Yeni sohbette `/devam` bu satırı görünce oyun durumunu ve NPC hafızalarını o daldan geri getirir (`scripts/geri_yukle.sh`).

Yerel CLI'da dosyalar diskte kaldığı için kaydetme ve geri getirme adımları bir şey yapmaz.

**Bağlam:** `.claude/settings.json` içindeki `autoCompactWindow: 650000` ayarı, sohbetin 650 bin token'a kadar özetlenmeden sürmesini sağlar. Bu değer modelin bağlam penceresini aşamaz.

## Komutlar

- **Senaryo kartı** (`senaryo: ... başlat`, şablonu `murim_gm.md` bölüm 9'da): Yeni oyun başlatır. Varsa eski oyun `arsiv/` klasörüne taşınır.
- **`/durum`, `/defter`:** Karakterin bildiklerini gösterir.
- **`/atla <süre>`:** Zamanı ilerletir. Ajan NPC'ler bu süreyi kendileri yaşar.
- **`/kayıt`:** Gizli defteri, başında `/devam` olan bir DURUM bloğu olarak verir. Yeni sohbete aynen yapıştırırsın.
- **`/devam <blok>`:** Oyuna bloktan devam eder. NPC hafızaları `npc/` klasöründe durduğu için NPC'ler kaldıkları yerden sürer.

## Yapı

| Yol | İçerik |
|---|---|
| `CLAUDE.md` | GM talimatı |
| `kurallar/` | `murim_gm.md` (ek işlenmiş), `murim_evren.json` (v5.1.1, ek işlenmiş), `npc_kurallari.md` (NPC ajanlarına verilen özet) |
| `.claude/commands/` | `/durum`, `/defter`, `/atla`, `/kayıt`, `/devam` |
| `.claude/agents/npc.md` | NPC'yi oynayan ajan |
| `.claude/agents/npc-yaratici.md` | Yeni NPC'yi yaratan ajan |
| `.claude/hooks/npc_gizlilik.py` | GM'in `npc/` klasörüne erişimini engeller; her NPC ajanını yalnızca kendi dosyalarına bağlar |
| `oyun/` | GM'in kayıtları: kart, durum, NPC kamu kartları |
| `npc/<id>/` | NPC'nin gizli künyesi ve hafızası |

## Spoiler uyarısı

`npc/` klasörünü açarsan NPC'lerin sırlarını görürsün. Sohbette GM'in ajanlara gönderdiği paketleri ve ajanların cevaplarını gösteren araç çıktıları da açılabilir; spoiler istemiyorsan onları genişletme.
