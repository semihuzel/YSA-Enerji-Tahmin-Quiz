# Değerlendirme Sorularının Cevapları

### 1. Bu problem neden bir regresyon problemidir?

Tahmin edilen değer (günlük enerji tüketimi, kWh) **sürekli bir sayıdır**; 18,4 veya 27,93 gibi herhangi bir değer alabilir. Sınıflandırmada ise çıktı "düşük / yüksek" gibi sınırlı sayıda kategoriden biridir. Bu nedenle çıkış katmanında tek nöron ve doğrusal aktivasyon, değerlendirmede de doğruluk (accuracy) yerine MSE, MAE, RMSE ve R² kullanıldı.

### 2. MSE ve MAE kayıp fonksiyonları arasındaki fark nedir?

- **MSE**, hataların **karelerinin** ortalamasıdır: `ortalama((gerçek − tahmin)²)`. Birimi kWh²'dir.
- **MAE**, hataların **mutlak değerlerinin** ortalamasıdır: `ortalama(|gerçek − tahmin|)`. Birimi kWh'tir, bu yüzden yorumlaması kolaydır.

Gradyanları da farklıdır. MSE'nin gradyanı hata küçüldükçe küçülür; MAE'nin gradyanının büyüklüğü hatadan bağımsız olarak sabittir. MSE koşullu ortalamayı, MAE koşullu medyanı tahmin etmeye yönelir.

### 3. Hangi kayıp fonksiyonu büyük tahmin hatalarına karşı daha duyarlıdır?

**MSE.** Hatanın karesini aldığı için büyük hatalar orantısız biçimde cezalandırılır:

| Hata | MSE'ye katkısı | MAE'ye katkısı |
|---|---|---|
| 1 kWh | 1 | 1 |
| 10 kWh | 100 | 10 |

Hata 10 katına çıkınca MSE'ye katkısı 100 katına, MAE'ye katkısı 10 katına çıkar. Büyük hatalar çok maliyetliyse MSE, veride aykırı değerler varsa MAE daha uygundur.

### 4. Optimizer ve kayıp fonksiyonu arasındaki fark nedir?

- **Kayıp fonksiyonu** modelin ne kadar yanıldığını **ölçer** (bu projede MSE ve MAE).
- **Optimizer** bu hatayı azaltmak için ağırlıkların nasıl **güncelleneceğini** belirler (bu projede Adam, öğrenme oranı 0,001).

Kayıp hesaplanır, geri yayılım ile gradyanları bulunur, optimizer da bu gradyanlarla ağırlıkları günceller. Kısaca kayıp fonksiyonu hedefi, optimizer ise hedefe gitme yöntemini tanımlar.

### 5. Modeli kaydetmenin ve yeniden yüklemenin avantajları nelerdir?

- Eğitim tekrarlanmaz; zaman ve işlem gücünden tasarruf edilir.
- Model başka bir bilgisayarda veya uygulamada kullanılabilir.
- Aynı ağırlıklar kullanıldığı için sonuçlar tekrarlanabilir.
- Eğitime kalınan yerden devam edilebilir, çünkü `.keras` dosyası mimariyi, ağırlıkları ve optimizer durumunu birlikte saklar.

Ölçeklendirme nesnesi de modelle birlikte kaydedilmelidir. Yeni veriler eğitimdekiyle aynı ortalama ve standart sapmayla dönüştürülmezse tahminler yanlış olur.
