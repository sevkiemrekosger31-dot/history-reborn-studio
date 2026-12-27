# History Reborn Studio

Herkesin bildiği tarihi olayları kesit çizimle anlatan, tamamen otomatik bir YouTube stüdyosu. Bütün çizimler, ses ve efektler bu depodaki kodla GitHub'ın kendi makinesinde üretilir. Video başına ücretli hiçbir servis çağrılmaz.

| Yayın | Ne zaman (Türkiye) | Nereden | İş akışı |
| --- | --- | --- | --- |
| Shorts | Her gün 03:00 ve 20:00 | `shorts/queue.json` | [full-auto.yml](.github/workflows/full-auto.yml) |
| Uzun video | 3 günde bir 23:00 (yazın 22:00) | `films/queue.json` | [long-film.yml](.github/workflows/long-film.yml) |

GitHub saatinde başlamayabilir. Bu yüzden her yayın için gün içinde birkaç kontrol vardır. Erken biten video YouTube'a gizli yüklenir ve saatinde YouTube tarafından açılır.

## Nasıl çalışır

1. Sıradaki bölüm seçilir. Daha önce yayınlanan ya da kanalda aynı başlıkla duran hiçbir bölüm seçilmez.
2. Metin yerel sesle okunur ve her satır geri dinlenip kontrol edilir.
3. Görüntü, müzik, efekt ve kapak çizilir.
4. Süre, ses seviyesi, donuk ya da boş görüntü, kapak ve altyazı kontrol edilir. Biri bile geçmezse yayın olmaz.
5. Video bir kez yüklenir. Kapak ve altyazı eklenir. Kayıt `records/` altına yazılır.

Shorts ile uzun videolar birbirinin parçası ya da devamı değildir. Her konu bir kez anlatılır, testler tekrarı reddeder.

## Stok

`python stock.py` rafta kaç günlük bölüm olduğunu gösterir. Raf azaldığında Claude'daki zamanlanmış görevler yeni bölümleri [GUIDE.md](GUIDE.md) kurallarına göre hazırlar, [check-episodes.yml](.github/workflows/check-episodes.yml) onları baştan sona üretip dener. Bu iş akışı yayın yapamaz.

## Gerekenler

GitHub'da **Settings → Secrets and variables → Actions**:

- Secrets: `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`, isteğe bağlı `YOUTUBE_CAPTIONS_REFRESH_TOKEN`
- Variables: `YOUTUBE_CHANNEL_ID`

`ANTHROPIC_API_KEY`, `OPENAI_API_KEY` ve `FISH_AUDIO_API_KEY` artık yayında kullanılmaz.

## Bir şey ters giderse

Önce Actions özetine ve YouTube Studio'daki son videolara bakın. Video Studio'da duruyorsa yeniden yüklemeyin, eksik kapağı ya da altyazıyı elle ekleyin. `records/film-….json` dosyasında `reserved` yazan bir film yüklenmiş olabilir, önce Studio'yu kontrol edin.

## Eski sistem

`generate_history.py`, `make_history_video.py`, `production.py`, `editorial.py`, `flight*.py`, `editions/` ve bunlara ait testler önceki yapay zekâ görselli sistemden kaldı. Yayında kullanılmıyorlar, geri dönmek gerekirse diye duruyorlar. `records/` içindeki eski kayıtlar korunur.
