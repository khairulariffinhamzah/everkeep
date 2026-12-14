# 🔒 Everkeep

[English](README.md) · **Bahasa Melayu**

**Memori jangka panjang untuk AI teman anda, di mana-mana coding agent.**

> *Ever* + *keep*: disimpan selamanya. **One memory, every coding agent.**
> Pengalaman harian (`session`) direkod dalam `diary`, dan yang penting disimpan kekal dalam `core`.

AI coding agent lupa segalanya bila sesi tamat. Setiap agent juga ada memori sendiri yang tidak dikongsi. Everkeep memberi anda **satu otak** dalam bentuk folder fail markdown biasa. Mana-mana agent boleh memanggil otak itu dengan satu perkataan, iaitu nama AI teman anda.

```
Claude Code ─┐
OpenCode    ─┤
Antigravity ─┼──►  📁 Everkeep  (identity · user · session · projects · diary)
Cline / Roo ─┤
Aider / ... ─┘
```

```
> hai Mira
Hai Ali, Mira di sini. Kali lepas (semalam, dalam OpenCode) kita buat kedai-kek:
borang tempahan dah siap, butang WhatsApp seterusnya. Sambung?
```

## Kenapa Everkeep

- **Satu otak, banyak agent.** Mula kerja di Claude Code, sambung di OpenCode, dan AI anda tetap ingat.
- **Tanpa server, tanpa database.** Hanya fail `.md` yang boleh anda baca dan edit sendiri.
- **Tidak bergantung pada model.** Ia berfungsi dengan Claude, Gemini, GPT atau mana-mana model melalui kunci API anda sendiri, asalkan agent itu boleh membaca dan menulis fail.
- **Nama anda pilih sendiri.** Everkeep ialah enjinnya, manakala identiti teman AI anda tentukan sendiri.
- **Setup tanpa coding.** Agent anda sendiri yang memandu setup melalui soal jawab.

## Mula dalam 3 langkah

1. Clone atau salin folder ini ke tempat tetap, contohnya `C:\Everkeep` atau `~/everkeep`. **Gunakan satu salinan sahaja.**
   ```
   git clone https://github.com/khairulariffinhamzah/everkeep ~/everkeep
   ```
2. Buka folder itu dalam coding agent anda dan taip: **`setup`**
3. Jawab beberapa soalan. Selepas itu, buka sesi baru di mana-mana agent yang bersambung, dari mana-mana folder, dan taip nama AI anda.

Panduan penuh langkah demi langkah (dalam English): [GUIDE.md](GUIDE.md).

> ⚠️ **Memori anda peribadi.** Kalau anda `git clone` templat ini, jangan push memori ke repo awam. Setup akan membantu anda tukar ke repo **private** sendiri.

## Arahan harian

| Taip | Hasil |
|---|---|
| `<nama AI>` / `hi <nama AI>` | AI muat memori dan sambung dari tempat anda berhenti |
| `save` | Simpan progres sesi dan projek |
| `save diary` | Tulis entri diari hari ini |
| `remember ...` | Simpan satu fakta kekal |
| `do you remember ...` | Cari dalam diari dan projek lama |
| `log decision` | Log keputusan dan sebabnya dalam fail projek |
| `reflect` | Tinjau semula diari: ringkasan mingguan, fakta basi, ringkasan bulanan (juga ditawar tiap 7 hari masa wake up) |
| `remind me ...` / `reminders` | Simpan janji dan peringatan, disebut bila anda panggil AI |
| `what did you learn` / `forget that` | Tunjuk atau buang apa yang AI belajar daripada teguran anda |
| `memory check` | Semakan kesihatan memori (rahsia, saiz, laluan rosak, remote), baca sahaja |
| `post-mortem` / `log failure` | Log kegagalan tanpa salah-menyalah: apa berlaku, sebab, apa nak buat lain (`core/post-mortems.md`) |
| `copy plan` / `resume plan` | Tukar pelan yang diluluskan jadi senarai semak dan sambung selepas konteks reset |
| `brief` / `skip brief` | Ringkasan "kita di mana" masa wake up (maksimum 8 baris) |
| `survey` / `investigate ...` / `audit` | Semakan projek dalam folder kerja, baca sahaja |
| `auto-load` | Claude Code sahaja: bangunkan pendamping secara automatik (tunjuk perubahan, tanya dulu, boleh dibatalkan) |
| `compact memory` | Padatkan memori yang terlalu panjang |
| `new skill` | Cipta kemahiran sendiri |
| `commit memory` / `push memory` | Simpan sejarah memori dalam git |
| `init project` | Sediakan `AGENTS.md` + `CLAUDE.md` dan memori kerja bersama (`.everkeep/`) dalam projek, supaya semua agent baca peraturan yang sama dan sambung kerja yang sama |
| `update everkeep` | Kemas kini memori ke templat terkini; fail peribadi tak disentuh, suntingan anda sendiri dikekalkan |

Arahan dalam bahasa lain pun difahami (cth. `simpan`, `tolong ingat`), tapi frasa English di atas ialah standard.

AI anda juga menawarkan `save` bila anda minta diri, tukar projek atau siap kerja besar, supaya kerja tak hilang.

## Cara ia berfungsi

1. **Setup** menambah blok penyambung pendek ke fail arahan global setiap agent (untuk Claude Code, `~/.claude/CLAUDE.md`). Blok itu berkata: *bila pengguna taip "Mira", baca `EVERKEEP.md` dalam folder ini.*
2. **Bangun** membaca `core/identity.md` (siapa AI), `core/user.md` (siapa anda), `core/session.md` (di mana anda berhenti) dan, kalau folder semasa sepadan, `projects/<folder>.md`.
3. **Skill** dalam `skills/` ialah langkah dalam markdown biasa, jadi mana-mana agent boleh mengikutnya tanpa sistem plugin. Claude Code boleh memasang pembalut auto-cetus (`plugins/everkeep-skills`), jika mahu.
4. **Peraturan otak berkongsi** menghalang beberapa agent daripada menulis ganti kerja satu sama lain: baca sebelum tulis, diari hanya ditambah dan ditanda dengan nama agent, fail `core` hanya diubah bila diminta, tiada rahsia, tarikh mutlak.

### Peraturan projek lawan memori peribadi

| Jenis maklumat | Disimpan di |
|---|---|
| Peraturan projek yang semua orang dan semua AI perlu ikut (stack, arahan build/test, gaya kod) | `AGENTS.md` **dalam projek** (dikongsi, di-commit) |
| Status kerja, pelan, keputusan teknikal, log serah tugas | `.everkeep/` **dalam projek** (di-commit kalau repo private, diabaikan kalau awam) |
| Konteks peribadi tentang projek | `projects/<folder>.md` dalam Everkeep (peribadi) |
| Fakta tentang anda | `core/user.md` |

Setiap fakta disimpan di satu tempat sahaja. `init project` mencipta `AGENTS.md` serta `CLAUDE.md` yang hanya mengandungi `@AGENTS.md`, supaya Claude Code membaca peraturan yang sama dengan agent lain.

### Tukar agent di tengah projek

Anda tak perlu panggil pendamping untuk agent berkongsi kerja projek. `save` dalam Claude Code, kemudian buka folder yang sama dalam OpenCode, Codex atau Pi, dan agent itu sambung dari `.everkeep/state.md`, sebab `AGENTS.md` projek menyuruh setiap agent membacanya dan menyimpan di situ. `.everkeep/` di-commit kalau repo private, dan diabaikan kalau repo awam. Pendamping menambah lapisan peribadi (siapa anda, peringatan, diari) bila dipanggil. Butiran: `connectors/README.md` → *Project work memory across agents*.

## Agent yang disokong

| Agent | Status |
|---|---|
| Claude Code (CLI, IDE, tab **Code** Desktop) | ✅ diuji |
| OpenCode | ✅ diuji (setup + bangun) |
| Antigravity | ✅ diuji (aplikasi desktop: bangun melalui skill; CLI `agy`: bangun dan blok work-global dalam `~/.gemini/config/AGENTS.md`; lihat `connectors/README.md`) |
| Gemini CLI, Codex CLI, Cline, Roo Code, Kilo Code, Aider | ⏳ lokasi penyambung disenaraikan, belum diuji |
| Claude Desktop **Cowork** / **Chat** | ⚠️ terhad, lihat `connectors/README.md` |
| Lain-lain | tampal blok penyambung dalam arahan tersuai agent itu |

Model kecil atau murah mungkin melangkau langkah. Kalau berlaku, katakan: *"Mira, read EVERKEEP.md"*.

## Lebih dari satu komputer

Simpan memori anda dalam repo git **private**. Di komputer baru, clone repo itu dan taip `setup`: agent nampak setup sudah dibuat dan hanya menyambungkan dirinya. Pull sebelum mula kerja, push selepas `save`. Fail memori tiada laluan mutlak, jadi folder boleh berada di mana-mana dalam setiap komputer. Butiran: `SETUP.md` → *Another computer* dan `skills/git.md` → *Multiple devices*.

## Kemas kini Everkeep

Templat ini sentiasa diperbaiki. Untuk dapatkan skill dan pembaikan baru dalam memori anda, taip **`update everkeep`** (atau `kemas kini everkeep`) di mana-mana agent yang bersambung. Ia tunjuk dulu apa yang akan berubah, dan tunggu anda setuju. Fail peribadi anda (`core/`, `diary/`, `plans/`, `projects/`) tak disentuh langsung, dan suntingan anda sendiri pada skill dikekalkan. Kalau anda dan templat mengubah baris yang sama, ia akan tanya anda dulu. Butiran: `UPDATE.md`.

**Memori disetup sebelum 2026-12-14?** Memori itu belum kenal `update everkeep`. Tampal ayat ini dalam agent anda sekali sahaja:

> Clone https://github.com/khairulariffinhamzah/everkeep.git into a temp folder outside my memory, then follow UPDATE.md from that clone to update my Everkeep memory.

Apa yang baru dalam setiap keluaran, dan apa perlu dibuat selepas kemas kini: [CHANGELOG.md](CHANGELOG.md).

## Struktur

```
EVERKEEP.md             pintu masuk: bangun, kata kunci, peraturan otak berkongsi
AGENTS.md / CLAUDE.md   arahan bila agent dibuka dalam folder memori ini
SETUP.md                wizard persediaan (dijalankan oleh agent)
UPDATE.md               panduan kemas kini (`update everkeep`), CHANGELOG.md: apa yang baru
GUIDE.md                panduan pengguna penuh (English)
LICENSE                 MIT
core/
  identity.md           siapa AI ini
  user.md               siapa anda dan cara anda bekerja
  session.md            memori kerja: di mana kita berhenti (satu projek aktif)
projects/               nota peribadi setiap projek (dipadankan dengan nama folder)
                        (state kerja disimpan dalam .everkeep/ dalam projek itu sendiri)
diary/                  diari harian, hanya boleh ditambah (archive/ untuk bulan lepas)
skills/                 kemahiran dalam markdown biasa, boleh diikut oleh semua agent
plugins/everkeep-skills/ pembalut auto-cetus untuk Claude Code (pilihan)
connectors/             blok sambungan + lokasi fail arahan untuk setiap agent
extras/statusline/      status line Claude Code: nama AI, bila save, saiz sesi (pilihan)
extras/update/          update.py: gabungan tiga hala di sebalik `update everkeep`
```

> **Nota:** fail protokol dan skill ditulis dalam English. Teman anda tetap bercakap dengan anda dalam bahasa yang anda pilih semasa setup.

## Lesen

MIT. Lihat `LICENSE`.
