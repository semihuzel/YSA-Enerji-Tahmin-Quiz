"""Kaydedilen modeli yükler ve eğitim yapmadan 3 ev senaryosu için tahmin üretir."""
import os

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

import joblib
import keras
import pandas as pd

model = keras.models.load_model("enerji_tahmin_modeli.keras")
scaler = joblib.load("olceklendirici.joblib")

senaryolar = pd.DataFrame(
    [[22, 1, 5, 3], [33, 4, 12, 6], [2, 6, 18, 10]],
    columns=["ortam_sicakligi_c", "kisi_sayisi", "aktif_cihaz_sayisi", "ort_kullanim_suresi_saat"],
    index=["Tek kişi, ılık gün", "4 kişilik aile, sıcak gün", "6 kişilik ev, soğuk gün"],
)

tahminler = model.predict(scaler.transform(senaryolar), verbose=0).ravel()
for ad, kwh in zip(senaryolar.index, tahminler):
    print(f"{ad:<28} {kwh:6.2f} kWh")
