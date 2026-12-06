# Lembar Tugas: Misi Loiter 200 m Tercepat

## Konteks

Kita menguji cara merancang misi otomatis untuk wahana sayap tetap. Yang dikerjakan bukan menerbangkan drone sungguhan, tapi menyusun daftar perintah dan setelan yang membuat satu misi selesai secepat mungkin tanpa melanggar batas aman.

Semua pengujian pakai **simulator** (Mission Planner dengan SITL, model Plane). Tidak perlu hardware.

## Misi yang harus dibuat

Urutannya wajib seperti ini:

1. Lepas landas dari titik home, menanjak ke ketinggian misi.
2. Terbang menuju titik loiter, **200 meter dari titik lepas landas**.
3. Berputar mengelilingi titik itu, **minimal 1 putaran penuh (360 derajat)**.
4. Kembali ke titik lepas landas sampai berada **di atas titik home**. Mendarat dan disarm tidak wajib.

Yang bebas kamu tentukan: arah putaran, ketinggian (maksimum 50 m), radius putaran, kecepatan jelajah, jenis perintah loiter, dan jalur berangkat atau pulang.

## Waktu yang dihitung

Waktu dari pesawat **ARMED sampai pertama kali kembali masuk radius 30 m dari home**, di ketinggian minimal 20 m di atas titik home, setelah putaran penuh selesai. Bukan cuma waktu di udara, bukan waktu sejak mode AUTO dinyalakan, dan bukan sampai mendarat.

Misi dinyatakan sah kalau semuanya terpenuhi:

- Ada bukti minimal 1 putaran penuh di sekitar titik loiter 200 m, terlihat dari grafik track di log.
- Pesawat kembali masuk radius 30 m dari titik home pada ketinggian minimal 20 m di atas home.
- Tidak ada pelanggaran fence selama misi (tidak ada pesan pelanggaran di log).
- Tidak ada crash sebelum pesawat mencapai titik home.

Kalau salah satu gagal, waktunya tidak dihitung. Percobaan ulang, tidak ada penalti.

Waktu berhenti di titik pertama track masuk radius 30 m home, bukan saat mendarat. Setelah titik itu, apa pun yang terjadi tidak dinilai. Di lapangan, titik ini setara dengan pesawat kembali di atas kepala pilot di titik lepas landas.

## Patokan pembanding

`contoh/baseline.waypoints` dan `contoh/baseline.param` berisi misi yang sengaja dibuat lambat: loiter 480 detik, radius 80 m, kecepatan 10,5 m/s. Misi contoh ini juga berakhir di titik home, bukan mendarat.

Jalankan dulu misi itu apa adanya, catat waktunya sebagai patokan pribadimu. Setelah itu baru bikin versi cepat. Jangan salin angkanya, karena angka itu yang harus kamu kalahkan.

Baca isi kedua berkas itu untuk paham formatnya. Format `.waypoints` adalah QGC WPL 110, format `.param` adalah `NAMA,NILAI` per baris.

## Yang dikumpulkan

Satu repo GitHub publik, tautannya dikirim lewat Google Classroom. Isinya:

```
nama-repo/
├── README.md
├── missions/
│   ├── wahana.waypoints      daftar perintah misi, format QGC WPL 110
│   └── wahana.param          parameter yang dipakai, format NAMA,NILAI
└── bukti/
    ├── 01-param.png
    ├── 02-plan.png
    ├── 03-track.png
    └── 04-log-waktu.png
```

Aturan isi repo:

- Pakai nama repo yang jelas, contoh `tugas-loiter-200-namamu`.
- Jangan taruh file log (`.tlog`, `.bin`), dump parameter, atau file besar. Bukti cukup screenshot.
- Commit bertahap, jangan sekali commit isi semuanya. Pesan commit jelas.
- `.param` ditulis `NAMA,NILAI` per baris, tanpa tanda `#` dan tanpa spasi, karena pembaca parameter Mission Planner tidak menerima komentar.

## Isi README

README adalah laporan kamu dan pengganti presentasi. Wajib ada:

1. **Ringkasan hasil**: tabel waktu 3 kali percobaan, median, waktu patokan, dan persentase lebih cepat.
2. **Cara mengukur waktu**: dari mana angka itu diambil (screenshot log di bagian bukti), dan potongan mana yang dihitung.
3. **Isi misi**: tabel perintah per baris, termasuk ketinggian dan radius, plus alasan tiap baris.
4. **Parameter dan alasannya**: tabel `parameter | nilai | satuan | kenapa`. Ini bagian yang paling dinilai. "Supaya cepat" bukan alasan. Hubungkan dengan angka fisik wahana, misalnya kecepatan jelajah dan jari-jari belok.
5. **Percobaan yang gagal**: apa yang kamu coba, hasilnya berapa, kenapa kamu tinggalkan. Ini wajib, bukan opsional. Percobaan gagal yang dicatat menunjukkan kamu paham batasnya.
6. **Screenshot**: minimal 4, dengan caption di bawah tiap gambar yang menjelaskan apa yang sedang terlihat.
7. **Cara menjalankan ulang**: langkah dari buka simulator sampai kembali ke home, cukup detail sehingga orang lain bisa mengulang dan dapat waktu yang mirip.

Kerangka README ada di `docs/TEMPLATE-README.md`. Tinggal diisi.

## Petunjuk arah, bukan jawaban

- Di mode AUTO, besar lingkaran loiter tidak selalu mengikuti angka radius di baris misi. Baca dokumentasi ArduPlane dan uji sendiri untuk tahu parameter mana yang benar-benar mengendalikan ukuran lingkaran.
- Jari-jari belok sebuah pesawat mengikuti `R = v^2 / (g * tan(bank))`. Artinya radius kecil menuntut bank besar atau kecepatan rendah. Keduanya ada batasnya: bank dibatasi `ROLL_LIMIT_DEG`, kecepatan rendah dibatasi stall.
- Ada lebih dari satu perintah loiter. Cek dokumentasi MAVLink untuk `MAV_CMD_NAV_LOITER_UNLIM`, `LOITER_TIME`, `LOITER_TURNS`, dan `LOITER_TO_ALT`, lalu pilih yang paling menguntungkan untuk kasus ini.
- Loiter berhenti bukan berarti misi selesai. Pulang ke titik awal juga butuh waktu, dan cara masuk ke titik home bisa memangkas atau menambah puluhan detik.

## Aturan main

- Boleh diskusi antar peserta. Tidak boleh menyalin berkas misi atau parameter milik peserta lain. Kalau dua repo isinya sama persis, keduanya dinilai ulang.
- Boleh pakai dokumentasi ArduPilot, forum, dan sumber lain. Sebutkan di README kalau kamu memakai referensi.
- Semua angka di README harus bisa kamu pertahankan kalau ditanya. Jangan tulis hasil yang tidak pernah kamu jalankan.

## Penilaian

| Bagian | Bobot | Yang dilihat |
|--------|-------|--------------|
| Waktu misi | 40 | Median 3 percobaan. Peserta tercepat dapat poin penuh, yang lain diskalakan proporsional. Semua yang lebih cepat dari patokan dapat nilai minimal 60% di bagian ini. |
| README dan penalaran | 30 | Angka dijelaskan, ada kaitan dengan fisika wahana, percobaan gagal dicatat |
| Keabsahan misi | 20 | Kembali ke home, 1 putaran penuh terbukti, fence tidak dilanggar, 3 percobaan konsisten |
| Kebersihan repo | 10 | Struktur rapi, commit wajar, tidak ada file log, screenshot ada caption |

Nilai tambah: tunjukkan bagaimana angkanya harus berubah kalau wahananya lebih berat atau lebih ringan. Satu paragraf yang benar lebih berharga dari sepuluh percobaan tanpa penjelasan.

## Batas waktu

Dikumpulkan **[isi tanggal]**. Tautan repo dikirim sebagai komentar di tugas Google Classroom, bukan lewat chat pribadi.

Kalau ada yang macet lebih dari sehari, tulis pertanyaan di komentar tugas, jangan tunggu sampai akhir.