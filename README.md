# YSA ile Akıllı Evde Enerji Tüketimi Tahmini

## Projenin amacı

Bir akıllı evin **günlük enerji tüketimini (kWh)** dört bilgiden tahmin eden bir yapay sinir ağı geliştirmek: ortam sıcaklığı, evdeki kişi sayısı, aktif cihaz sayısı ve ortalama cihaz kullanım süresi. Aynı mimari MSE ve MAE kayıp fonksiyonlarıyla ayrı ayrı eğitilip karşılaştırılmıştır.

## Veri seti

`enerji_veri_seti.csv`, 2000 satırlık **sentetik** bir veri setidir ve şu formülle üretilmiştir:

```
tüketim = 3 + 0,8·kişi + 0,12·cihaz·saat + 0,35·|sıcaklık − 21| + Normal(0, 1)
```

Eksik değer yoktur. Veri %80 eğitim (1600) ve %20 test (400) olarak ayrılmış, `StandardScaler` yalnızca eğitim verisine uydurulmuştur.

## Model mimarisi

| Katman | Nöron | Aktivasyon | Parametre |
|---|---|---|---|
| Giriş | 4 özellik | – | 0 |
| Gizli 1 | 64 | ReLU | 320 |
| Gizli 2 | 32 | ReLU | 2080 |
| Gizli 3 | 16 | ReLU | 528 |
| Çıkış | 1 | Doğrusal | 17 |
| **Toplam** | | | **2945** |

## Kayıp fonksiyonları ve eğitim

- **MSE** (Mean Squared Error): hataların karelerinin ortalaması; büyük hataları daha ağır cezalandırır.
- **MAE** (Mean Absolute Error): hataların mutlak değerlerinin ortalaması; aykırı değerlere daha dayanıklıdır.

İki model de Adam (öğrenme oranı 0,001), 20 epoch, batch size 32 ve validation split 0,20 ile eğitilmiştir. Veri bölümleri, başlangıç ağırlıkları ve mini-batch sırası aynıdır.

## Model karşılaştırma sonuçları

Aynı 400 satırlık test verisinde:

| Model | MSE | MAE | RMSE | R² |
|---|---|---|---|---|
| MSE ile eğitilen | 2,279 | 1,202 | 1,510 | 0,944 |
| **MAE ile eğitilen** | **1,437** | **0,962** | **1,199** | **0,964** |

**MAE ile eğitilen model daha başarılıdır** ve `enerji_tahmin_modeli.keras` olarak kaydedilmiştir. MSE modelinin kaybı 20. epoch'ta hâlâ düşmektedir. Fark büyük ölçüde MAE modelinin bu süre içinde daha hızlı yakınsamasından kaynaklanır; MAE'nin her zaman daha iyi olduğunu göstermez.

![Eğitim ve doğrulama kaybı](grafikler/kayip_grafikleri.png)

![Gerçek ve tahmin edilen tüketim](grafikler/gercek_tahmin.png)

## Kaydedilen modelle tahminler

| Senaryo | Sıcaklık | Kişi | Cihaz | Süre | Tahmin | Formül değeri |
|---|---|---|---|---|---|---|
| Tek kişi, ılık gün | 22 °C | 1 | 5 | 3 saat | 7,90 kWh | 5,95 kWh |
| 4 kişilik aile, sıcak gün | 33 °C | 4 | 12 | 6 saat | 19,37 kWh | 19,04 kWh |
| 6 kişilik ev, soğuk gün | 2 °C | 6 | 18 | 10 saat | 35,92 kWh | 36,05 kWh |

Model, tüketimin çok düşük olduğu ilk senaryoda yaklaşık 2 kWh fazla tahmin yapmaktadır.

## Değerlendirme soruları

Daha ayrıntılı cevaplar: [`CEVAPLAR.md`](CEVAPLAR.md)

**1. Bu problem neden bir regresyon problemidir?**
Tahmin edilen değer, yani günlük enerji tüketimi (kWh), sürekli bir sayıdır. Sınıflandırmada ise çıktı "düşük / yüksek" gibi sınırlı sayıda kategoriden biri olurdu. Bu yüzden çıkışta tek nöron ve doğrusal aktivasyon kullanılmıştır.

**2. MSE ve MAE kayıp fonksiyonları arasındaki fark nedir?**
MSE hataların karelerinin, MAE ise mutlak değerlerinin ortalamasını alır. MSE'nin birimi kWh², MAE'ninki kWh'tir; bu nedenle MAE'yi yorumlamak daha kolaydır.

**3. Hangi kayıp fonksiyonu büyük tahmin hatalarına karşı daha duyarlıdır?**
MSE. Hata 1 kWh'ten 10 kWh'e çıkarsa MSE'ye katkısı 1'den 100'e, MAE'ye katkısı 1'den 10'a çıkar. MAE bu yüzden aykırı değerlere daha dayanıklıdır.

**4. Optimizer ve kayıp fonksiyonu arasındaki fark nedir?**
Kayıp fonksiyonu modelin ne kadar yanıldığını ölçer (MSE, MAE). Optimizer ise bu hatayı azaltmak için ağırlıkların nasıl güncelleneceğini belirler (Adam, öğrenme oranı 0,001).

**5. Modeli kaydetmenin ve yeniden yüklemenin avantajları nelerdir?**
Eğitim tekrarlanmaz, model başka bir bilgisayarda veya uygulamada kullanılabilir, aynı girdiye aynı tahmin üretilir ve eğitime kalınan yerden devam edilebilir. Yeni verilerin doğru dönüştürülmesi için ölçeklendirme nesnesi de modelle birlikte kaydedilmelidir.

## Çalıştırma

```bash
pip install -r requirements.txt
jupyter notebook enerji_tahmin.ipynb   # tüm süreç
python tahmin.py                       # yalnızca kaydedilen modelle tahmin
```

## Dosyalar

| Dosya | İçerik |
|---|---|
| `enerji_tahmin.ipynb` | Veri üretimi, eğitim, değerlendirme (çıktılarıyla) |
| `tahmin.py` | Eğitim yapmadan tahmin |
| `enerji_veri_seti.csv` | Veri seti |
| `enerji_tahmin_modeli.keras` | Kaydedilen model |
| `olceklendirici.joblib` | Kaydedilen ölçeklendirme nesnesi |
| `model_karsilastirma.csv` | Test metrikleri |
| `grafikler/` | Performans grafikleri |
| `CEVAPLAR.md` | Değerlendirme sorularının cevapları |
