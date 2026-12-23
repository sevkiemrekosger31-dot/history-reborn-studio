# History Reborn Studio

Konu havuzundan tarihî bir olay seçer. Kaynak ve bütçe kontrollerinden sonra kanalı ve başlığı doğrular. Ses, görüntü ve altyazıları hazırlayıp son kontrolleri geçen videoyu yükler. Teslim ve maliyet bilgileri `records/` altında saklanır.

## Otomatik yayın

[Aktif iş akışı](.github/workflows/full-auto.yml) günde iki yayın hedefler. GitHub kontrolleri üretimi erken başlatabilir. Erken biten video YouTube’a gizli yüklenir ve hedef saatte açılmak üzere planlanır. Yükleyici, YouTube'un döndürdüğü görünürlük ve zamanı doğrular. Geciken video yalnızca kendi yayın aralığındaysa herkese açık yüklenir. İşleme süresi ve zamanlayıcı gecikmesi yayın saatini etkileyebilir.

| Hedef (Türkiye) | Hedef (UTC) | Kontroller (UTC) |
| --- | --- | --- |
| 03:00 | 00:00 | Önceki gün 18:47, 21:03 ve aynı gün 00:19 |
| 20:00 | 17:00 | 11:07, 14:22, 17:07 |

Her hedef için tek bir üretim başlar. Manuel başlatma yalnızca içinde bulunulan aralığı kontrol eder. Yedek kontroller başarısız bir üretimi otomatik tekrarlamaz. Üretim başlamışsa aynı hedef için yeni bir çalışmaya izin verilmez. Önceki yükleme girişimi yeniden denemeyi engeller. Onaysız teslimler dahil video kimliği bulunan tüm kayıtlar saklanır.

## Anlatım

İlk karede olayın ana nesnesi ya da eylemi görünür. İkinci cümle kimin nasıl etkilendiğini açıklar. Dört bölümde olay, karşılaşılan engel, alınan karar ve belgelenmiş sonuç aynı hikâye üzerinden anlatılır. Her bölümün genel görünümü ve yakın planı aynı sahneden üretilir. Ses, ekrana gömülü altyazı ve ayrı İngilizce SRT aynı onaylanmış metni kullanır.

## Kurulum

Python 3.11, FFmpeg ve DejaVu yazı tipleri gerekir. Ayrıntılı kurulum adımları iş akışında bulunur. GitHub’da **Settings → Secrets and variables → Actions** altında aşağıdaki adları kullanın.

- Secrets — `ANTHROPIC_API_KEY`, `FISH_AUDIO_API_KEY`, `OPENAI_API_KEY`, `YOUTUBE_CAPTIONS_REFRESH_TOKEN`, `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`
- Variables — `FISH_AUDIO_VOICE_ID`, `HISTORY_MAX_ESTIMATE_USD`, `YOUTUBE_CHANNEL_ID`

`YOUTUBE_CAPTIONS_REFRESH_TOKEN` yalnızca ek altyazı yetkisi için kullanılır. `HISTORY_MAX_ESTIMATE_USD` tanımlanmadığında tahmin sınırı 0,40 USD'dir. Video üretimi için Fish Audio'nun ücretsiz modeli doğrulanır.

Eski `README.txt` ve `KURULUM_TR.md` arşivdeki deneme sürümünü anlatır. Güncel kurulum ve zamanlama için bu sayfa ile `full-auto.yml` esas alınır. Kaynak ve yayın kontrollerini geçersiz kılmayın. Eski özel yükleme testi bile gerçek bir YouTube işlemi yapar.

## Yerel kontrol

Ayrı bir Python ortamında proje kökünden çalıştırın. Testler yayın yapmaz. Canlı iş akışını deneme amacıyla başlatmayın.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

## Hata durumunda

Önce Actions özetini ve YouTube Studio’daki son videoları kontrol edin. `topic_history.json` ile ilgili çalışmanın `records/` kaydını karşılaştırın. Video mevcutsa altyazı veya maliyet kaydı sorununu ayrı giderin. Yeniden yükleme yapmayın.

Sürüm geri alınacaksa ilgili kod değişikliğini ayrı bir PR ile geri alın. Yayın geçmişini ve sonradan eklenen kayıtları koruyun.

### Senaryo bütçesi ve yedek konular

Sınır her üretim çalışması için tahmini API maliyetidir. Aynı çalışmanın önceki tahminleri yeniden denemede korunur. Her yeni metin aşamasından önce kalan doğrulamalar, ses kontrolü ve dört görsel için pay ayrılır. Tutarlar hizmet sağlayıcı faturasıyla farklılık gösterebilir.

İlk taslakta en az üç farklı engelleyici sorun varsa veya yeniden yazım ve doğrulama için pay kalmazsa ikinci konuya geçilir. Uyarılar bu sayıya dahil edilmez. İkinci konu için önce `editions/reserve/` altındaki kullanılmamış bir metin seçilir. Konu kimliği standart geçmişe işlenir. Bu metinler de tarih, kaynak ve mükerrer başlık kontrollerinden geçer. Yedekler tükendiğinde bütçe elveriyorsa standart konu havuzu kullanılır. Yeni bir üretim veya yükleme hakkı açılmaz. Onaylanan metin yoksa yayın durur.
