# Snapshot Serengeti – Görsel Gömmelerin Kümelenmesi

Makine Öğrenmesi dersi dönem projesi · Yusuf Sünbül (24080410025). Kamera tuzağı fotoğraflarından ön-eğitimli ağlarla (ResNet-50, ViT-B/16)
gömme çıkarılıp etiket kullanmadan kümeleniyor, sonuçlar gerçek tür etiketleriyle **ARI** ve **NMI** ile değerlendiriliyor.

## Çalıştırma

**Colab:** `serengeti_kumeleme.ipynb` dosyasını Colab'da açın, *Çalışma zamanı → GPU* seçip *Tümünü çalıştır* deyin.
Veri (meta veriler + seçilen 1800 görüntü) LILA'nın herkese açık Google Cloud deposundan otomatik indiriliyor.

**Yerel:**
```bash
pip install -r requirements.txt
jupyter notebook serengeti_kumeleme.ipynb
```

İlk çalıştırma ~1 GB meta veri indiriyor. Görüntüler ve gömmeler `veri/` ve `ciktilar/` altına kaydediliyor,
tekrar çalıştırmada bu adımlar atlanıyor.

## Klasörler

| Yol | İçerik |
|---|---|
| `serengeti_kumeleme.ipynb` | Tüm proje (EDA, örneklem, gömme, kümeleme, hata analizi, sonuç) |
| `ciktilar/orneklem.csv` | Kullanılan 1800 görüntünün listesi ve meta verileri |
| `ciktilar/sonuc_*.csv` | Deney sonuç tabloları |
| `ciktilar/sekiller/` | Notebook'taki tüm grafikler (PNG) |
| `web_uygulama/` | Sonuçları tarayıcıda keşfetmek için web uygulaması (`index.html`) ve verisini hazırlayan `veri_hazirla.py` |

## Problem ve başarı ölçütü

- **Girdi:** kamera tuzağı fotoğrafı (tam kare ya da hayvanın kırpılmış bölgesi). **Çıktı:** her fotoğraf için bir küme numarası.
- **Hedef değişken:** tür (12 sınıf). Sadece değerlendirmede kullanılıyor, kümelemeye girmiyor.
- **Ana ölçüt:** ARI. Yanında NMI, siluet, Macar eşlemesiyle doğruluk, tür bazında F1 ve 20 başlangıçta kararlılık raporlanıyor.
- **Başarı ölçütü:** ARI'nin baz çizgilerin (rastgele atama; ham piksel / renk histogramı + K-Means) açıkça üzerinde olması,
  farklı başlangıçlarda tutarlı olması ve kümelerin gözle incelendiğinde anlamlı olması.

## Özet sonuç

| Gömme | Algoritma | ARI | NMI |
|---|---|---|---|
| Rastgele atama (baz çizgi) | – | 0.00 | 0.01 |
| Ham piksel / renk histogramı (baz çizgi) | K-Means | 0.03–0.04 | 0.07–0.08 |
| ResNet-50, tam kare | K-Means | 0.30 | 0.50 |
| ViT-B/16, tam kare | K-Means | 0.30 | 0.50 |
| ResNet-50, bbox kırpılmış | K-Means | 0.53 | 0.70 |
| ViT-B/16, bbox kırpılmış | K-Means | 0.56 | 0.72 |
| ViT-B/16, bbox kırpılmış | Spectral | **0.60** | **0.74** |

Hayvanı kırpmak, algoritma değiştirmekten çok daha büyük fark yaratıyor. Tam karede kümeler türden çok
sahne tipini ve gece/gündüz koşulunu yakalıyor.

## Veri sızıntısına karşı önlemler

Çekim başına tek kare, kamera başına tür başına en fazla 10 görüntü, gömmeler sadece piksellerden, ön işleme
etiketlere bakılmadan sabit (L2), en iyi gömme seçiminin etiketsiz siluet skoruyla da aynı çıktığı kontrol ediliyor,
denetimli referansta kameraya göre gruplu çapraz doğrulama. Ayrıntılar notebook'ta 4.2 ve 6.1.1 bölümlerinde.

## Sınırlılıklar ve etik

Veri, yöntem ve etik sınırlılıklar notebook'un 8. bölümünde. Kısaca: kırpma kutuları insan etiketlerinden geliyor,
ImageNet bazı türleri zaten içeriyor, örneklem küçük ve dengeli. Kamera tuzağı verisi nesli tehlikedeki türlerin
konumunu gösterebildiği için koordinat yayımlanmadı, insan görüntüleri örnekleme alınmadı.

## Veri seti ve lisans

**Lisans:** Community Data License Agreement – Permissive 1.0 (CDLA-Permissive-1.0), LILA BC üzerinden.

Swanson et al. (2015), *Snapshot Serengeti, high-frequency annotated camera trap images of 40 mammalian
species in an African savanna*, Scientific Data 2:150026. LILA BC: https://lila.science/datasets/snapshot-serengeti
