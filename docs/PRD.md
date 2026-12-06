# PRD: Tugas Misi Loiter 200 m Tercepat (trainer-loiter-200)

Dokumen ini mendefinisikan tujuan, batasan teknis, alur kerja peserta maupun penilai, serta kriteria verifikasi otomatis untuk repositori tugas magang divisi UAV.

## 1. Tujuan produk

Menyediakan paket tugas standar yang terukur, adil, dan bebas kebutuhan perangkat keras fisik bagi peserta magang divisi UAV menggunakan simulator ArduPlane SITL dan Mission Planner.

## 2. Alur kerja pengguna

1. **Peserta magang:**
   - Membaca `docs/TUGAS.md` untuk memahami aturan urutan terbang, batas ketinggian, geofence, dan cara pengukuran waktu.
   - Menjalankan misi acuan (`contoh/baseline.waypoints` dan `contoh/baseline.param`) sebagai patokan awal.
   - Merancang berkas misi (`missions/wahana.waypoints`) dan parameter (`params/wahana.param`), lalu memeriksa keabsahan statisnya menggunakan `python3 tools/validate_mission.py`.
   - Menjalankan tiga kali percobaan sah di ArduPlane SITL, mencatat log waktu dari status `ARMED` hingga wahana pertama kali kembali masuk radius 30 m di atas titik home (ketinggian minimal 20 m) setelah satu putaran penuh selesai, serta mengisi laporan berdasarkan `docs/TEMPLATE-README.md`.
2. **Penilai (reviewer):**
   - Menjalankan validator statis pada berkas misi dan parameter peserta.
   - Memeriksa grafik lintasan, log waktu, alasan fisika parameter (`R = v^2 / (g * tan(bank))`), dan catatan percobaan gagal pada README peserta.

## 3. Spesifikasi aturan misi

- **Format berkas misi:** `QGC WPL 110` (tab-separated, 12 kolom standar Mission Planner).
- **Titik lepas landas (Home):** Waypoint indeks `0` sebagai koordinat acuan.
- **Tahap misi wajib:**
  1. Lepas landas dari titik home dan naik ke ketinggian misi.
  2. Terbang ke titik loiter berjarak sekitar **200 m** (toleransi pemeriksaan statis ±15 m untuk koordinat pusat loiter) dari titik home.
  3. Melakukan loiter minimal 1 putaran penuh (`MAV_CMD_NAV_LOITER_UNLIM` 17, `LOITER_TURNS` 18, `LOITER_TIME` 19, atau `LOITER_TO_ALT` 31).
  4. Kembali menuju atas titik home (masuk radius <= 30 m dari home pada ketinggian relatif >= 20 m). Pendaratan dan disarm tidak diwajibkan.
- **Batas keamanan:**
  - Ketinggian relatif seluruh waypoint udara <= **50 m**.
  - Geofence wajib aktif (`FENCE_ENABLE = 1`) dan `FENCE_ALT_MAX <= 50` (atau sesuai batas misi).

## 4. Kriteria penerimaan repositori

- Seluruh dokumen (`README.md`, `docs/TUGAS.md`, `docs/TEMPLATE-README.md`) konsisten menggunakan aturan selesai di atas titik home (radius 30 m, tinggi >= 20 m).
- Berkas `contoh/baseline.waypoints` dan `contoh/baseline.param` lolos pemeriksaan `python3 tools/validate_mission.py contoh/baseline.waypoints --param contoh/baseline.param`.
- Pengujian unit otomatis (`python3 -m unittest discover -s tests -v`) lulus seluruhnya tanpa dependensi eksternal di luar pustaka standar Python.
