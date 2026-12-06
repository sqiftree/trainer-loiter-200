# Worklog

## 6 Des 2026: Aturan selesai di atas home, PRD, dan validator misi statis

- Merapikan aturan selesai misi di `README.md`, `docs/TUGAS.md`, `docs/TEMPLATE-README.md`, dan `contoh/baseline.waypoints` agar batas akhir dihitung saat pesawat kembali masuk radius 30 m dari home pada ketinggian minimal 20 m (mendarat dan disarm tidak wajib).
- Menambahkan `docs/PRD.md` sebagai kerangka spesifikasi dan kriteria penerimaan repositori.
- Menambahkan `tools/validate_mission.py` untuk memeriksa header `QGC WPL 110`, tahapan takeoff dan loiter, jarak titik loiter 200 m dari home, batas tinggi 50 m, syarat titik akhir di home, geofence, serta peringatan jari-jari belok minimum teoritis (`R = v^2 / (g * tan(bank))`).
- Menambahkan pengujian unit `tests/test_validate_mission.py` (7 skenario pengujian) menggunakan pustaka standar Python.
