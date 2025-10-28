# Les Privat Ito (Online)

Web service dan website Les Privat Ito (Matematika & Fisika) dengan penyimpanan permanen.

## 🚀 Cara Deploy (Gratis + HTTPS)

### 1. Deploy Backend
1. Buka [https://render.com](https://render.com)
2. Buat akun, pilih **New Web Service**
3. Upload folder ini
4. Pilih:
   - Runtime: Python 3
   - Start Command:
     ```
     uvicorn main:app --host 0.0.0.0 --port 10000
     ```
5. Render akan memberi link HTTPS, misalnya:
   ```
   https://lesprivat-ito.onrender.com
   ```

### 2. Deploy Frontend
1. Buka [https://app.netlify.com](https://app.netlify.com)
2. Upload folder `web/`
3. Edit file `web/script.js`, ubah baris pertama menjadi:
   ```js
   const API = "https://lesprivat-ito.onrender.com/api";
   ```
4. Publikasikan — kamu akan dapat link HTTPS seperti:
   ```
   https://lesprivatito.netlify.app
   ```

### 3. Gunakan
- Semua testimoni tersimpan permanen di database online (SQLite)
- Siapa pun bisa membuka halaman dan membaca testimoni
- Kamu bisa download file CSV dari:
  ```
  https://lesprivat-ito.onrender.com/api/export
  ```
