# HistoryReborn yayın düzeni

Ana iş akışı `full-auto.yml`, her gün UTC 00.00 ve 17.00 için planlanır. GitHub işi geciktirebilir. Elle başlatmak da yayın yapar. Sadece kontrolleri çalıştırmak için `history-check.yml` kullanılır. Bu ikinci akışta karşılaştırma seçilirse yalnızca okuma izniyle son 50 yüklemenin herkese açık olanlarına bakılır.

## İçerik

- `editorial.py` içinde kanal adı, metin kuralları, seslendirmede kullanılacak okunuşlar ve sürümler tutulur. Yeni bir biçim denendiğinde şablon veya istem sürümü değiştirilir.
- `editions/ireland1847.json` hazır bir taslaktır. Kaynak notları özgün özetlerdir. Sadece birebir aynı konu seçildiğinde devreye girer. Tarih ve kaynak incelemeleri bu bölümde de zorunludur. Diğer bölümlerde konu havuzu ve otomatik yazım devam eder. Yedi konu için ABD Ulusal Park Servisi yayınları da kaynak havuzuna alınır.
- Rakamların kabul edilen kaynak metninde bulunması ayrıca kontrol edilir. Cümledeki anlam, farklı tahminler ve yazıyla ifade edilen sayılar tarih ve kaynak incelemelerine bırakılır. Bu otomatik kontroller insan doğrulaması garantisi vermez.
- Ses tanıma zamanlama içindir. Görüntüye gömülen metin ve İngilizce SRT onaylı senaryodan gelir. Olası okunuş farkları `speech_check.json` içinde görünür. Büyük farklar veya uzun eksikler görsel üretimini durdurur.
- YouTube seçilebilir altyazı için mevcut izinler kullanılır. Ayrı yetki sağlanmışsa aynı istemci ve kanal için `YOUTUBE_CAPTIONS_REFRESH_TOKEN` kullanılabilir. Bu sır isteğe bağlıdır. Altyazı gönderimi başarısız olursa video tekrar yüklenmez. `cc.json` içindeki submitted yalnızca gönderimin kabulünü ifade eder.

## Takip

Her yüklemenin kaydı `records/` altındadır. İşin özel sonuç paketinde, yedi gün süreyle senaryo, kaynaklar, kullanım özeti, ses, kontroller, ASS ve SRT saklanır. Başarısız bir işte önce bu paketteki manifest ve varsa yükleme kimliği kontrol edilir. Yeniden çalıştırma aynı GitHub iş numarasıyla yapıldığında kayıtlı senaryo ve tamamlanmış medya dosyaları anahtar ve içerik kontrolünden geçerek kullanılabilir. Yeni elle başlatma başka bir yayın açar.

`performance.csv` son yüklemelerin o andaki herkese açık toplam sayılarını, yayında geçen saati ve başlıkta yıl olup olmadığını içerir. Bin izlenmeye düşen tahmini API gideri yalnızca maliyet kaydı olan ve izlenmiş videolarda gösterilir. Eski videoların gideri ve erişilemeyen metrikler boş kalır. Farklı yaştaki videoların toplamları eşit süreli performans ölçümü vermez.

`HISTORY_MAX_ESTIMATE_USD` varsayılan olarak 0,40 USD değerindedir. Her ücretli adımdan önce mevcut tahmin ve kalan görsel ihtiyacı kontrol edilir. Bu yaklaşık bir durdurma eşiğidir. Fiyatlar, eksik yanıtlar ve son çağrının tutarı nedeniyle fatura değişebilir. GitHub çalışma süresi bu hesaba dahil edilmez. Birim fiyat varsayımları `usage_history.py` dosyasındadır.
