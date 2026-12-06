# Tugas: Misi Loiter 200 m Tercepat (ArduPlane)

Lembar tugas untuk peserta magang divisi UAV. Semua berkas di repo ini boleh dibaca ulang dan dipakai sebagai acuan.

## Ringkas

Buat satu misi otomatis di **simulator**, bukan di pesawat sungguhan. Urutannya: lepas landas, terbang ke titik 200 meter dari titik lepas landas, berputar minimal satu lap, lalu kembali sampai di atas titik lepas landas. Mendarat tidak wajib. Yang dinilai adalah **total waktu misi**, dengan syarat misinya sah.

Tidak ada hardware yang dibutuhkan. Cukup Mission Planner dengan simulasi SITL model Plane.

## Isi repo ini

| Berkas | Isi |
|--------|-----|
| `docs/TUGAS.md` | Lembar tugas lengkap: kriteria, cara ukur waktu, rubrik, aturan |
| `docs/TEMPLATE-README.md` | Kerangka README yang kamu isi |
| `docs/PRD.md` | Spesifikasi teknis repositori dan alur verifikasi |
| `contoh/baseline.waypoints` | Misi contoh yang **lambat**, dipakai sebagai format dan pembanding waktu |
| `contoh/baseline.param` | Parameter misi contoh |
| `tools/validate_mission.py` | Validator statis berkas `.waypoints` dan `.param` |

Baca `docs/TUGAS.md` dulu. Sisanya rujukan.

## Cek berkas misi secara otomatis

Sebelum menjalankan simulasi di Mission Planner, kamu bisa memeriksa format misi, jarak titik loiter 200 m, batas ketinggian 50 m, geofence, dan jari-jari belok minimum teoritis dengan pustaka standar Python:

```sh
python3 tools/validate_mission.py contoh/baseline.waypoints --param contoh/baseline.param
python3 -m unittest discover -s tests -v
```

## Yang dikumpulkan

Satu repo GitHub **publik** per peserta, tautannya dikirim sebagai komentar di tugas Google Classroom. Bukan kirim ZIP, bukan kirim lewat chat.

## Patokan pembanding

Misi di `contoh/` memakai loiter 480 detik dengan radius 80 m dan kecepatan 10,5 m/s. Itu sengaja dibuat lambat. Tugasmu membuat versi yang lebih cepat, dan menjelaskan kenapa versimu lebih cepat.

Format berkasnya boleh kamu tiru. Angkanya jangan, karena angka itu justru yang harus kamu kalahkan.