# Mount Giga 2D

**Mount Giga 2D** adalah game *2D Mountain Adventure* (platformer) di mana pemain memanjat gunung, melewati berbagai platform dan tangga, serta mencapai garis finish melalui beberapa *checkpoint*.

## Kontrol Permainan
* **A / D** atau **Panah Kiri / Kanan**: Bergerak
* **SPACE**: Lompat
* **W / S**: Memanjat tangga
* **ESC**: Jeda (Pause)
* **Tahan tombol Reset 1 detik**: Reset permainan

## Cara Menjalankan Game

### Dari Build (`.exe`)
Build Windows dibuat otomatis oleh GitHub Actions. Untuk membuatnya secara manual:
1. Buka tab **Actions** di repositori GitHub.
2. Pilih workflow **Build Windows EXE**, lalu klik **Run workflow**.
3. Setelah proses selesai, unduh artifact **MountGiga2D-Windows-EXE**.
4. Ekstrak ZIP hasil unduhan dan klik dua kali `MountGiga2D.exe`.

File `.exe` sudah menyertakan Python, Pygame, dan aset game; Python tidak perlu dipasang di komputer untuk memainkannya.

### Dari Kode Sumber (Source Code)
Pastikan Python dan dependensi sudah terpasang, lalu jalankan di terminal:
```bash
pip install -r requirements.txt
python main.py
```

## Versi & Teknologi
* **Python**: 3.13 (di-build dengan 3.12.6)
* **Pygame**: 2.6.1
* **PyInstaller**: 6.22.3

## Daftar Anggota Kelompok
* Naflah Ikbar Kanamay (145)
* Dzaki Shofian Hizbullah (297)
* Muhamad Daffa'ul Fikri (495)
* Naufal Hanafiah (497)
* Muhammad Rizky Suprapto (2023_454)
* Muhammad Farabil Hafizh (327)