# 🛍️ Customer Segmentation with RFM & K-Means

## 📌 Pendahuluan
Proyek ini bertujuan untuk melakukan segmentasi pelanggan menggunakan analisis **RFM (Recency, Frequency, Monetary)**  
dan clustering dengan algoritma **K-Means**.  

Dengan segmentasi ini, perusahaan dapat memahami perilaku pelanggan, membuat strategi marketing yang lebih efektif,  
dan meningkatkan retensi pelanggan.

---

## ⚙️ Langkah Analisis

1. **Preprocessing Data**  
   - Menghapus nilai kosong pada `Customer ID`.  
   - Menghapus transaksi dengan kode invoice mengandung `"C"` (cancel).  
   - Memfilter transaksi agar hanya menyertakan `Quantity > 0` dan `Price > 0`.  
   - Mengubah tipe data `InvoiceDate` menjadi `datetime` dan `Customer ID` menjadi `int`.  

2. **RFM Analysis**  
   - **Recency** → Kapan terakhir customer bertransaksi.  
   - **Frequency** → Berapa kali customer berbelanja.  
   - **Monetary** → Total nilai belanja customer.  

3. **Clustering dengan K-Means**  
   - Menentukan jumlah cluster optimal menggunakan **Elbow Method**.  
   - Mengelompokkan customer berdasarkan nilai RFM.  

4. **Visualisasi**  
   - Scatter plot segmentasi customer (Recency vs Monetary).  
   - Rata-rata RFM tiap cluster.  

---

## 📊 Hasil & Insight

- **Cluster 0** → Customer yang jarang belanja, nilai transaksi rendah.  
- **Cluster 1** → High-value customers (sering belanja, nilai transaksi tinggi).  
- **Cluster 2** → Customer baru/aktif dengan transaksi sedang.  
- **Cluster 3** → Customer lama, masih aktif tapi nilai belanja menengah.  

💡 *Insight Bisnis*:  
- Fokuskan promo eksklusif pada **Cluster 1** untuk menjaga loyalitas.  
- Berikan diskon/promo ke **Cluster 0** untuk mengaktifkan kembali.  
- Dorong **Cluster 2 & 3** naik ke cluster pelanggan premium.

---

## 📈 Visualisasi
Contoh visualisasi hasil clustering:  

![Cluster Result](images/cluster.png)

---

## 🚀 Cara Menjalankan
1. Clone repo:
   ```bash
   git clone https://github.com/username/customer-segmentation.git
2. Masuk Folder Project:
   ```bash
   cd customer-segmentation
3. Install dependecies
   ```bash
   pip install -r requirements.txt
4. Jalankan script utama :
   ```bash 
   python src/main.py
   
🛠️ Tools & Library

Python 3.x

Pandas

NumPy

Scikit-Learn

Matplotlib

Seaborn