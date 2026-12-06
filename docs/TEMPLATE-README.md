# Misi Loiter 200 m Tercepat, Wahana Sayap Tetap

Nama: **isi nama**
Tanggal: **isi tanggal**
Simulator: ArduPlane SITL, Mission Planner **isi versi**

## Ringkasan hasil

| Percobaan | Waktu armed sampai kembali di home (detik) |
|-----------|--------------------------------------------|
| 1 | |
| 2 | |
| 3 | |
| **Median** | |
| Patokan repo contoh | |
| Selisih | **isi persen** lebih cepat |

Satu paragraf: apa yang akhirnya kamu pilih dan kenapa itu yang tercepat.

## Cara mengukur waktu

Dari mana angkanya diambil, misalnya log telemetry Mission Planner atau DataFlash, dan baris mana yang dibaca. Sebutkan potongan yang dihitung: armed, takeoff, masuk lingkaran, keluar lingkaran, masuk radius 30 m home.

Screenshot pendukung: `bukti/04-log-waktu.png`.

## Isi misi

| # | Perintah | Lat, Lon | Alt (m) | Param | Alasan |
|---|----------|----------|---------|-------|--------|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

## Parameter dan alasannya

| Parameter | Nilai | Satuan | Kenapa |
|-----------|-------|--------|--------|
| | | | |

Untuk tiap baris, jelaskan kaitannya dengan angka fisik, bukan cuma "supaya cepat". Contoh bentuk penalaran: radius belok minimum pada bank 30 derajat dan kecepatan 12 m/s adalah sekian meter, jadi radius loiter diisi sekian.

## Percobaan yang gagal

| Yang dicoba | Hasil | Kenapa ditinggalkan |
|-------------|-------|---------------------|
| | | |

Minimal tiga baris. Kalau tidak ada yang gagal, berarti belum mencoba cukup.

## Screenshot

### 1. Parameter termuat
`bukti/01-param.png`

Caption: apa yang terlihat dan apa yang membuktikan parameter sudah masuk ke flight controller.

### 2. Rencana misi di peta
`bukti/02-plan.png`

Caption: jarak loiter dari home, arah putaran, titik akhir di home.

### 3. Track saat terbang
`bukti/03-track.png`

Caption: bukti satu putaran penuh dan jalur pulang.

### 4. Pembacaan waktu
`bukti/04-log-waktu.png`

Caption: titik armed, titik masuk radius home, dan selisihnya.

## Cara menjalankan ulang

1. Buka Mission Planner, tab Simulation, pilih model Plane. Tunggu sampai terhubung.
2. Load `missions/wahana.param` di Full Parameter List, lalu Write Params. Pesawat harus disarm.
3. Tab PLAN, Load WP File, pilih `missions/wahana.waypoints`, lalu Write WPs.
4. Read WPs untuk memastikan yang tersimpan sama dengan yang kamu kirim.
5. Cek fence aktif: `FENCE_ENABLE` 1, `FENCE_RADIUS`, `FENCE_ALT_MAX`.
6. Arm, ganti ke AUTO, dan catat waktu armed sampai track masuk radius 30 m home.
7. Ulangi 3 kali, laporkan mediannya.

## Batasan dan catatan

Hal yang belum sempat kamu uji, asumsi yang kamu pakai, dan hal yang menurutmu bisa bikin hasil ini beda di wahana lain.