# Mount Giga 2D – P2 Gameplay Programmer

## Implementasi progress
- `camera.py`: kamera vertikal; objek dunia digambar dengan `y - camera_y`.
- `level.py`: `PLATFORMS`, `LADDERS`, `CHECKPOINTS` (x, y, indeks), `FINISH`.
- `checkpoint.py`: lentera checkpoint maju saja, debounce 0,5 detik, jarak jatuh, stun, SafetyNet, respawn dan fade.
- `main.py`: integrasi gerak, kamera, tangga 80 px/detik, finish dan pencatat waktu.
- Ledge grab disederhanakan/ditunda untuk progress ini.

## Kontrol
A/D atau panah kiri/kanan: gerak; SPACE: lompat/lepas tangga; W/S atau panah atas/bawah: panjat; R: reset.

## Jalankan
```powershell
py -3.13 -m pip install -r requirements.txt
py -3.13 main.py
```

## Build EXE lokal
```powershell
py -3.13 -m PyInstaller --onefile --windowed --name MountGiga2D main.py
```
Output: `dist/MountGiga2D.exe`.

## Format level untuk P4
Semua koordinat menggunakan world coordinate. Jangan mengubah bentuk tuple/list tanpa koordinasi dengan P4.
