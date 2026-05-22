#  E-Commerce Big Data Analysis Project (English)

This project is a **Memory-Efficient Data Analysis Optimization** pipeline designed to process a large e-commerce dataset (~550,000 rows) without exhausting or bloating the system's RAM.

# Architecture & Technical Features

- **Generator-Based Streaming:** The dataset is not loaded into memory all at once via `pd.read_csv`. Instead, it uses Python's custom generator architecture to stream and filter data row-by-row dynamically.
- **Pandas Batch Processing (Chunking):** Cleaned data streams are dynamically grouped into 100,000-row batches (chunks) and converted into Pandas DataFrames for fast, structured performance.
- **Advanced Data Cleaning:** The pipeline automatically eliminates cancelled transactions (`Quantity <= 0`), missing identifiers (`CustomerID`), and corrupted text fields (`Description`).

# Analytical Results (Business Intelligence Report)

- **Total Gross Revenue:** `8,911,407.90 £` (100% data integrity achieved by fully accounting for the final fractional batch of 97k rows).
- **Peak Transactional Hour:** `12:00 PM` (72,069 line items processed during this optimal window).
- **Top 3 Most In-Demand Products:**
  1. `PAPER CRAFT, LITTLE BIRDIE` (80,995 units sold)
  2. `MEDIUM CERAMIC TOP STORAGE JAR` (77,916 units sold)
  3. `WORLD WAR 2 GLIDERS ASSTD DESIGNS` (54,415 units sold)
- **Primary Revenue Driver (Country):** `United Kingdom` (`7,308,391.55 £` revenue generated, accounting for ~82% of gross turnover).

# Geographical Distribution Chart
![Country Revenue Distribution](ulke_ciro_dagilimi.png)
# Project Structure

```bash
├── data.csv              # Raw e-commerce dataset (550k+ rows)
├── analysis.py           # Optimized python pipeline analysis script
├── requirements.txt      # Project dependencies generated via pip freeze
└── README.md             # Project documentation and architectural overview






# E-Ticaret Büyük Veri Analizi Projesi

Bu proje, 550.000 satır civarı veriye sahip dev bir e-ticaret veri setini, bilgisayarın belleğini (RAM) tüketmeden ve şişirmeden işlemek için özel olarak tasarlanmış **RAM Dostu bir Veri Analiz Optimizasyonu** projesidir.

# Kullanılan Mimari ve Teknik Özellikler

- **Generator (Veri Akışı) Yapısı:** Veri setinin tamamı `pd.read_csv` ile tek seferde RAM'e yüklenmez. Python'ın jeneratör mimarisi kullanılarak veriler satır satır okunur ve filtrelenir.
- **Pandas Batch Processing (Chunking):** Filtrelenmiş temiz veriler, her biri 100.000 satırlık paketler (chunk) haline getirilerek Pandas DataFrame'ine aktarılır ve parça parça işlenir.
- **Gelişmiş Veri Temizleme:** Kod; iptal edilen siparişleri (`Quantity <= 0`), müşteri numarası olmayan bozuk satırları ve açıklaması boş olan kayıtları otomatik olarak ayıklar.

# Analiz Sonuçları (Rapor)

- **Hesaplanan Toplam Ciro:** `8.911.407.90 £` (Dosya sonundaki son 97 bin satırlık paket de hesaba katılarak tam veri doğruluğu sağlanmıştır).
- **En Yoğun Satış Saati:** `Saat 12:00` (Bu saat diliminde tam 72.069 adet sipariş satırı işlenmiştir).
- **En Popüler Ürünler (Top 3):**
  1. `PAPER CRAFT, LITTLE BIRDIE` (80.995 adet)
  2. `MEDIUM CERAMIC TOP STORAGE JAR` (77.916 adet)
  3. `WORLD WAR 2 GLIDERS ASSTD DESIGNS` (54.415 adet)
- **En Çok Ciro Getiren Lider Ülke:** `United Kingdom` (`7.308.391.55 £` ciro ile toplam hacmin yaklaşık %82'si).
# Görsel Ülke Dağılım Raporu
![Ülke Ciro Dağılımı](ulke_ciro_dagilimi.png)


# Proje Yapısı

├── data.csv              # 550 bin satırlık ham e-ticaret veri seti
├── analysis.py           # Senin yazdığın optimize analiz kodu
├── requirements.txt      # Kullanılan kütüphane listesi (Pandas vb.)
└── README.md             # Şu an hazırladığımız bu doküman

