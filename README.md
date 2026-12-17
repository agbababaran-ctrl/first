# MURIM — Metin Macerası (Claude Code)

GM ana ajandır. Adı olan her NPC'yi kendi alt ajanı oynar ve o ajan yalnızca kendi karakterini bilir.

## Oynamak

**Önerilen: bilgisayarda Claude Code CLI**
1. Repoyu klonla, klasöre gir ve `claude` çalıştır.
2. Açılışta çıkan "bu klasöre güveniyor musun" sorusunu **kabul et**. Kabul etmezsen gizlilik hook'u ve izinler devreye girmez.
3. Senaryo kartını yapıştır; oyun başlar.

**Bulut (web/mobil) oturumu da çalışır.** Tek fark şu: GM her sahne sonunda oyun durumunu oturumun dalına commit edip iter (`scripts/kaydet.sh`). Böylece konteyner geri alınsa da durum kaybolmaz. Yerel CLI'da dosyalar zaten diskte kaldığı için bu adım hiçbir şey yapmaz.

## Komutlar

- **Senaryo kartı yapıştırmak:** Yeni oyun başlatır. Varsa eski oyun `arsiv/` klasörüne taşınır.
- **`/ozet`:** Yeni bir sohbete taşımak için `/devam` bloğu üretir.
- **`/devam <blok>`:** Oyuna bloktan devam eder. NPC hafızaları `npc/` klasöründe durduğu için NPC'ler kaldıkları yerden sürer.

## Yapı

| Yol | İçerik |
|---|---|
| `CLAUDE.md` | GM talimatı |
| `kurallar/` | `murim_gm.md`, `murim_gm_ek.md`, `murim_evren.json` (v5.1.1, ek işlenmiş), `npc_kurallari.md` (NPC ajanlarına verilen özet) |
| `.claude/agents/npc.md` | NPC'yi oynayan ajan |
| `.claude/agents/npc-yaratici.md` | Yeni NPC'yi yaratan ajan |
| `.claude/hooks/npc_gizlilik.py` | GM'in `npc/` klasörüne erişimini engeller; her NPC ajanını yalnızca kendi dosyalarına bağlar |
| `oyun/` | GM'in kayıtları: kart, durum, NPC kamu kartları |
| `npc/<id>/` | NPC'nin gizli künyesi ve hafızası |

## Spoiler uyarısı

`npc/` klasörünü açarsan NPC'lerin sırlarını görürsün. Sohbette GM'in ajanlara gönderdiği paketleri ve ajanların cevaplarını gösteren araç çıktıları da açılabilir; spoiler istemiyorsan onları genişletme.
