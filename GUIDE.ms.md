# Panduan pengguna Everkeep

[English](GUIDE.md) · **Bahasa Melayu**

Panduan ini membawa anda melalui Everkeep, dari setup pertama hingga penggunaan harian. [README](README.ms.md) ialah versi ringkasnya. Senarai penuh arahan ada dalam `skills/README.md`.

Contoh di bawah menggunakan pendamping bernama **Mira** dan pengguna bernama **Ali**. Gunakan nama anda sendiri.

---

## 1. Apa yang anda perlukan

- Coding agent yang boleh membaca dan menulis fail: Claude Code, OpenCode, Antigravity, Codex, Pi dan lain-lain.
- **Git** (disyorkan): menyimpan sejarah memori dan membolehkan anda gunakannya di lebih dari satu komputer.
- **Python 3** (pilihan): digunakan oleh `update everkeep` dan status line Claude Code. Tanpa Python, kemas kini masih boleh dibuat secara manual.

## 2. Setup (sekali sahaja, kira-kira 5 minit)

1. Letakkan folder di tempat tetap dan simpan satu salinan sahaja:
   ```
   git clone https://github.com/khairulariffinhamzah/everkeep ~/everkeep
   ```
   Apa-apa nama folder boleh (`C:\Everkeep`, `~/mira`, ...). Pilih nama itu sebelum setup, kerana setup menulis laluan folder ini ke dalam tetapan setiap agent.
2. Buka folder itu dalam coding agent anda dan taip **`setup`**.
3. Jawab lima soalan: nama AI anda (ini juga perkataan untuk memanggilnya), nama anda, gaya hubungan, bahasa, dan zon masa.
4. Agent kemudian:
   - mengisi jawapan anda ke dalam fail memori;
   - menambah dua blok pendek ke fail arahan global setiap agent yang anda gunakan (contohnya `~/.claude/CLAUDE.md`). Ia menunjukkan teksnya dan membuat sandaran fail sebelum menulis. Satu blok memanggil pendamping anda; satu lagi memberitahu setiap agent cara menggunakan memori kerja projek;
   - menawarkan untuk menjadikan memori itu repo git **private**. Jangan sekali-kali push memori anda ke repo awam;
   - meminta anda menguji.
5. **Ujian:** buka sesi baru dalam mana-mana agent yang bersambung, dari folder lain, dan taip `Mira`. Ujian lulus jika Mira menyapa anda dengan nama.

## 3. Sehari biasa

```
> Mira
Hai Ali, Mira di sini.
- Sesi lepas: semalam dalam OpenCode, kedai-kek. Borang tempahan siap.
- Seterusnya: butang WhatsApp.
- Peringatan: hantar invois kepada Siti (esok).
Sambung butang WhatsApp?

> ya, jom
  ... anda bekerja seperti biasa ...

> save
Disimpan. kedai-kek/.everkeep/state.md: Next = uji butang di telefon.
Sesi dan log dikemas kini.
```

- **Bangun** membaca siapa Mira, siapa anda, di mana anda berhenti, peringatan anda, dan projek semasa — dari satu cache kecil (`core/digest.md`), jadi ia cepat dan jimat. Anda mendapat ringkasan pendek (maksimum 8 baris). Taip `skip brief` jika anda hanya mahu satu baris.
- **Save** menulis progres projek ke dalam folder `.everkeep/` projek itu, dan konteks peribadi ke dalam memori. Mira juga menawarkan `save` bila anda minta diri, tukar projek atau siap kerja besar.
- Arahan dalam bahasa anda sendiri pun berfungsi (contohnya `simpan`, `tolong ingat`).

## 4. Projek

### Sediakan setiap projek sekali: `init project`

Buka folder projek dalam agent anda dan taip **`init project`**. Agent menunjukkan draf dan menunggu anda setuju. Ia mencipta:

| Fail | Apa isinya |
|---|---|
| `AGENTS.md` | Peraturan projek yang dibaca setiap agent (stack, arahan build dan test, gaya kod), serta blok pendek memori kerja |
| `CLAUDE.md` | Satu baris, `@AGENTS.md`, supaya Claude Code membaca peraturan yang sama |
| `.everkeep/state.md` | Kedudukan kerja: sekarang, seterusnya, halangan, jangan lupa |
| `.everkeep/plan.md` | Senarai semak tugas |
| `.everkeep/decisions.md` | Pilihan teknikal dan sebabnya |
| `.everkeep/log.md` | Log serah tugas, satu entri setiap save, ditanda dengan nama agent |

Sama ada `.everkeep/` masuk ke dalam git projek bergantung pada repo:

| Repo projek | `.everkeep/` |
|---|---|
| Private, atau tiada remote | Di-commit: status kerja ikut bersama kod |
| Awam | Diabaikan: nota kekal di komputer anda |
| Repo pasukan | Pelan dan keputusan di-commit; status dan log kekal setempat |

### Tukar agent

Save dalam Claude Code, buka folder yang sama dalam OpenCode, Antigravity, Codex atau Pi, dan agent baru itu menyambung dari `.everkeep/state.md`. Anda tidak perlu memanggil Mira untuk ini: `AGENTS.md` projek (dan blok global yang dipasang semasa setup) memberitahu setiap agent untuk membaca dan menyimpan di situ. Memanggil Mira menambah lapisan peribadi: siapa anda, peringatan, diari.

Save tidak pernah commit projek. Commit bila anda sendiri mahu.

### Guna agent yang tiada dalam senarai

Everkeep hanya markdown biasa, jadi kebanyakan coding agent boleh menggunakannya, termasuk yang tiada dalam README.

**Kerja projek** biasanya tidak perlu apa-apa tambahan. Jika agent itu membaca `AGENTS.md` dalam folder projek (kebanyakannya begitu), ia mengikut blok work memory yang ditambah oleh `init project`: ia membaca `.everkeep/state.md` dan menyimpan di situ.

**Memanggil pendamping** memerlukan agent itu disambung sekali:

1. **Cari fail arahan globalnya.** Lihat dokumentasi agent itu untuk "global rules", "global instructions" atau kotak "Custom Instructions" / "System Prompt". Jika tidak pasti, tanya agent itu: "senaraikan fail arahan yang anda muatkan, dan folder home anda". Jangan teka: sesetengah agent mengabaikan fail yang nampak betul.
2. **Tambah dua blok** dari `connectors/CONNECTOR.md`: blok pendamping dan blok `everkeep:work-global`, dengan nama AI dan laluan memori anda diisi. Cara paling mudah: dalam agent yang sudah disambung, panggil Mira dan katakan "sambung Everkeep ke <agent>; fail globalnya ialah <laluan>". Mira mengisi blok, menunjukkan diff dan membuat sandaran fail sebelum menulis. Untuk agent yang hanya ada kotak tetapan, tampal teks yang sudah diisi sendiri.
3. **Jika agent hanya boleh membaca folder kerjanya**, benarkan folder memori dalam tetapannya atau dengan benderanya (contohnya `--include-directories` dalam Gemini CLI).
4. **Jika agent berjalan dalam WSL**, letakkan blok dalam folder home Linux (`/home/<user>`), dan tulis laluan memori sebagai `/mnt/c/...`.
5. **Uji** dalam sesi baru, dari folder kosong: taip `Mira`. Lulus jika agent membaca `EVERKEEP.md`, menyapa anda dengan brief ringkas, dan memori tiada perubahan baru (`git status` dalam folder memori).

## 5. Mengingat sesuatu

| Taip | Hasil |
|---|---|
| `remember I prefer short answers` | Menyimpan satu fakta kekal tentang anda |
| `do you remember the payment bug?` | Mencari dalam diari dan nota projek |
| `remind me to renew the domain on 3 March` | Disimpan dalam `core/reminders.md`, disebut bila anda memanggil Mira dekat tarikh itu |
| `log decision` | Mencatat pilihan antara beberapa pilihan, dan sebabnya |
| `save diary` | Menulis entri diari hari ini (hanya ditambah, tidak diubah) |
| `reflect` | Meninjau semula diari: ulasan mingguan, fakta basi, ringkasan bulanan. Ditawarkan setiap 7 hari |
| `what did you learn` / `forget that` | Menunjukkan atau membuang apa yang Mira belajar daripada teguran anda |

Bila Mira belajar sesuatu sendiri daripada teguran anda, ia bertanya dulu sebelum menyimpan apa-apa yang besar, dan tidak pernah menyimpan tekaan tanpa mengesahkannya dengan anda. Kata laluan, kunci dan rahsia lain tidak pernah disimpan.

## 6. Pelan

Bila anda dan agent bersetuju dengan satu pelan, taip **`copy plan`**. Pelan itu menjadi senarai semak dalam `.everkeep/plan.md`. Selepas konteks reset, atau dalam agent lain, taip **`resume plan`** untuk menyambung dari tugas pertama yang belum ditanda.

## 7. Menjaga kesihatan memori

- `memory check`: semakan kesihatan, baca sahaja (placeholder tertinggal, saiz fail, rahsia, remote git, laluan rosak, blok penyambung).
- `compact memory`: meringkaskan fail yang terlalu panjang dengan memindahkan bahagian lama ke diari. Ia menunjukkan ringkasan dan menunggu anda setuju sebelum menulis. (Ia juga berjalan sendiri bila `core/session.md` melebihi 150 baris.)
- `commit memory` / `push memory`: menyimpan sejarah dalam git. Push hanya ke repo private.

## 8. Lebih dari satu komputer

1. Di komputer baru, clone repo memori **private** anda (satu salinan setiap komputer).
2. Buka folder itu dalam agent dan taip `setup`. Agent nampak setup sudah dibuat dan hanya menyambungkan agent di komputer ini.
3. Pull sebelum mula kerja, push selepas save.

## 9. Kemas kini Everkeep

Taip **`update everkeep`** (atau `kemas kini everkeep`). Agent akan:
1. memuat turun templat terkini ke folder sementara;
2. menunjukkan apa yang akan berubah, dengan diff setiap fail, dan apa yang baru dari `CHANGELOG.md`;
3. menunggu anda setuju, kemudian menulis perubahan.

Fail peribadi anda (`core/`, `diary/`, `plans/`, `projects/`) tidak pernah disentuh, dan suntingan anda sendiri pada skill dikekalkan. Jika anda dan templat mengubah baris yang sama, agent menunjukkan kedua-dua versi dan anda pilih. Selepas itu, buat apa yang disenaraikan dalam "After updating" (contohnya, kemas kini blok penyambung).

Memori yang disetup sebelum 2026-12-14 belum kenal `update everkeep`: tampal ayat dari bahagian "Kemas kini Everkeep" dalam README sekali sahaja.

## 10. Bila ada masalah

| Masalah | Apa yang perlu dibuat |
|---|---|
| Agent tidak kenal nama Mira | Buka sesi **baru** (arahan dimuatkan semasa sesi bermula). Masih tidak kenal? Tanya: *"List every instructions file you have loaded, with paths, and tell me your home folder."* Kemudian tambah blok ke fail yang sebenarnya dibaca: `connectors/README.md` menyenaraikan lokasi untuk setiap agent |
| Model kecil atau murah melangkau langkah | Katakan: *"Mira, read EVERKEEP.md"* |
| Agent berjalan dalam WSL | Ia ada folder home Linux sendiri (`/home/<pengguna>`): sambungkan di situ, dengan laluan `/mnt/c/...` ke memori |
| Antigravity | CLI (`agy`) membaca `~/.gemini/config/AGENTS.md`; aplikasi desktop mungkin perlukan skill. Lihat `connectors/README.md` |
| Agent lain tidak menyambung kerja anda | Pastikan projek ada `.everkeep/` (taip `init project`), dan anda sudah save sebelum tukar agent |
| Anda alih atau namakan semula folder memori | Buka folder baru dan taip `setup` untuk menyambung semula agent dengan laluan baru |
| Kemas kini menunjukkan konflik | Fail itu tidak ditulis sehingga anda pilih. Pilih versi anda, versi templat, atau gabungan |
| Memori terasa lambat atau terlalu panjang | `compact memory` |

## 11. Privasi

- Memori anda peribadi: simpan dalam repo private atau di komputer anda sahaja.
- Fakta peribadi kekal dalam folder memori. Fail projek (`AGENTS.md`, `.everkeep/`) hanya untuk kerja.
- Tiada rahsia di mana-mana: kunci API dan kata laluan disimpan dalam pengurus kata laluan atau `.env`.
