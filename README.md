# Graph Analyzer & Path Finder (Python)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-Tkinter-green)
![Dependencies](https://img.shields.io/badge/Dependencies-None%20(Built--in)-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)

**Graph Analyzer & Path Finder** adalah program berbasis Python untuk membangun, memvisualisasikan, dan menganalisis struktur graf dari input **List Ketetanggaan (*Adjacency List*)**. Program ini dirancang untuk menghitung banyaknya jalur antar simpul (*simple paths*), menemukan jalur terpendek, mengonversi representasi graf ke matriks ketetanggaan, serta mendeteksi siklus.

Proyek ini tersedia dalam dua versi—**GUI (Tkinter)** dengan visualisasi graf otomatis dan **CLI (Terminal)**—serta dibangun menggunakan konsep *Object-Oriented Programming* (OOP) dengan pustaka bawaan Python (*standard library*), sehingga sangat ringan dan mudah dijalankan.

---

## Daftar Isi

1. [Fitur Utama](#fitur-utama)
2. [Struktur Proyek](#struktur-proyek)
3. [Prasyarat](#prasyarat)
4. [Cara Instalasi](#cara-instalasi)
5. [Cara Menjalankan Program](#cara-menjalankan-program)
6. [Panduan Penggunaan Lengkap](#panduan-penggunaan-lengkap)
7. [Algoritma & Kompleksitas](#algoritma--kompleksitas)
8. [Screenshot](#screenshot)
9. [Troubleshooting](#troubleshooting)

---

## Fitur Utama

* **Dua Mode Graf:** Mendukung **Graf Tak Berarah (*Undirected Graph*)** dan **Graf Berarah (*Directed Graph*)** lengkap dengan panah arah pada visualisasi.
* **Input & Output List Ketetanggaan:** Memungkinkan pengguna memasukkan graf dengan format sederhana (`SIMPUL: tetangga1, tetangga2`) dan menampilkannya kembali secara rapi.
* **Pencarian Semua Jalur (DFS Backtracking):** Menghitung total *simple path* (jalur tanpa mengulang simpul) dari simpul asal ke tujuan beserta daftar seluruh rute yang ditemukan.
* **Pencarian Jalur Terpendek (BFS):** Menemukan rute dengan jumlah langkah paling sedikit dan otomatis menyorot (*highlight*) jalur tersebut dengan warna hijau pada tampilan GUI.
* **Konversi Matriks Ketetanggaan:** Mengubah *Adjacency List* menjadi *Adjacency Matrix* secara instan.
* **Analisis Graf:**
  * Menghitung **Derajat Simpul** (*Degree* untuk graf tak berarah; *In-Degree* & *Out-Degree* untuk graf berarah).
  * **Deteksi Siklus (*Cycle Detection*)** untuk mengetahui apakah graf mengandung putaran (*cyclic*) atau tidak (*acyclic*).
* **Visualisasi Graf Real-Time (GUI):** Menggambar simpul dan sisi secara melingkar di Canvas Tkinter.
* **Mode Demo:** Menyediakan tombol **Muat Contoh** (graf simpul `A` sampai `F`) agar program dapat langsung diuji tanpa perlu mengetik dari awal.

---

## Struktur Proyek

```text
graph-analyzer-python/
├── graph_analyzer_gui.py   # Versi GUI menggunakan Tkinter + Visualisasi Graf
├── graph_analyzer.py       # Versi Terminal / CLI (opsional)
├── assets/
│   └── screenshot.png      # Tempat menyimpan screenshot aplikasi (opsional)
└── README.md               # Dokumentasi proyek
```

---

## Prasyarat

Program ini **tidak membutuhkan instalasi library pihak ketiga (`pip install`)** karena murni menggunakan modul bawaan Python (`tkinter`, `collections`, `math`).

Pastikan komputer Anda sudah terinstal:
* **Python 3.8 atau lebih baru** — [Download Python di sini](https://www.python.org/downloads/)
* **Git** (opsional, jika ingin melakukan `git clone`) — [Download Git di sini](https://git-scm.com/downloads)

Untuk mengecek apakah Python sudah terinstal, buka Terminal / Command Prompt lalu jalankan:
```bash
python --version
```
*(Di macOS atau Linux, gunakan `python3 --version`)*

---

## Cara Instalasi

### Opsi 1: Menggunakan Git (Direkomendasikan)
1. Buka Terminal / Command Prompt.
2. Clone repositori ini ke komputer Anda:
   ```bash
   git clone https://github.com/[username]/[nama-repo].git
   ```
3. Masuk ke direktori proyek:
   ```bash
   cd [nama-repo]
   ```

### Opsi 2: Download ZIP
1. Klik tombol hijau **Code** di halaman repositori GitHub ini.
2. Pilih **Download ZIP**.
3. Ekstrak file ZIP tersebut ke folder pilihan Anda.
4. Buka folder hasil ekstraksi menggunakan Terminal, Command Prompt, atau VS Code.

---

## Cara Menjalankan Program

### 1. Menjalankan Versi GUI (Tkinter)
Jalankan perintah berikut di terminal dari dalam folder proyek:

* **Windows:**
  ```bash
  python graph_analyzer_gui.py
  ```
* **macOS / Linux:**
  ```bash
  python3 graph_analyzer_gui.py
  ```

### 2. Menjalankan Versi Terminal / CLI
Jika Anda ingin menggunakan versi berbasis teks di terminal:
```bash
python graph_analyzer.py
```

---

## Panduan Penggunaan Lengkap

### A. Menggunakan Versi GUI (`graph_analyzer_gui.py`)

Saat pertama kali dibuka, aplikasi akan otomatis memuat graf contoh (`A` hingga `F`) agar Anda bisa langsung melihat tampilannya.

1. **Memilih Jenis Graf**
   * Pada panel kiri bagian **1. Jenis Graf**, pilih **Tak Berarah (Undirected)** atau **Berarah (Directed)**.
   * Visualisasi graf akan otomatis menyesuaikan (menambahkan panah jika mode *Directed* dipilih).

2. **Menginput List Ketetanggaan**
   * Pada bagian **2. Input List Ketetanggaan**, ketik data graf baris per baris dengan format:
     ```text
     SIMPUL: tetangga1, tetangga2
     ```
   * **Contoh Input:**
     ```text
     A: B, C
     B: D, E
     C: D, F
     D: E
     E: F
     F:
     ```
     > **Catatan:** Simpul yang tidak memiliki tetangga keluar (seperti `F:`) tetap dapat ditulis dengan mengosongkan bagian setelah tanda titik dua (`:`).
   * Klik tombol **Terapkan Graf** untuk memperbarui gambar graf di sebelah kanan.
   * Klik **Muat Contoh** untuk mengembalikan graf demo, atau **Reset** untuk mengosongkan seluruh graf.

3. **Mencari Banyaknya Jalur & Jalur Terpendek**
   * Pada bagian **3. Pencarian Jalur**, masukkan nama simpul pada kolom **Asal** (misal: `A`) dan **Tujuan** (misal: `F`).
   * Klik **Cari Semua Jalur (DFS)** untuk menampilkan jumlah total jalur dan daftar lengkap setiap rutenya di kotak Output.
   * Klik **Cari Jalur Terpendek (BFS)** untuk menemukan rute tercepat. Jalur terpendek akan otomatis disorot dengan **warna hijau** pada visualisasi graf.

4. **Melakukan Analisis Graf**
   * Pada bagian **4. Analisis Graf**, tersedia tiga tombol:
     * **Tampilkan List Ketetanggaan:** Mencetak representasi *adjacency list* di kotak Output.
     * **Tampilkan Matriks Ketetanggaan:** Mengonversi graf ke bentuk matriks `0` dan `1`.
     * **Derajat Simpul & Deteksi Siklus:** Menampilkan *degree* (*in/out-degree*) tiap simpul serta status apakah graf memiliki siklus.

### B. Menggunakan Versi CLI (`graph_analyzer.py`)
1. Pilih mode graf saat program dimulai (`1` untuk Tak Berarah, `2` untuk Berarah).
2. Pilih menu `1` untuk menginput *List Ketetanggaan* secara manual (ketik `selesai` jika sudah selesai), atau pilih menu `2` untuk memuat graf contoh.
3. Gunakan menu `3` hingga `8` untuk menampilkan hasil analisis, mencari jalur, atau menghapus sisi (*edge*).

---

## Algoritma & Kompleksitas

| Fitur | Algoritma / Struktur Data | Kompleksitas Waktu |
| :--- | :--- | :--- |
| Representasi Graf | Adjacency List (`dict`) | $O(V + E)$ memori |
| Semua Jalur (*Simple Paths*) | Depth-First Search (DFS) + Backtracking | $O(V!)$ kasus terburuk |
| Jalur Terpendek (*Unweighted*) | Breadth-First Search (BFS) | $O(V + E)$ |
| Konversi Matriks Ketetanggaan | Nested Loop / List Comprehension | $O(V^2)$ |
| Deteksi Siklus | DFS (*Recursion Stack* / *Parent Tracking*) | $O(V + E)$ |

*(Keterangan: $V$ = jumlah simpul / vertices, $E$ = jumlah sisi / edges)*

---

## Screenshot

<!-- Hapus tanda komentar di bawah ini setelah Anda menambahkan gambar screenshot di folder assets/ -->
<!-- ![Tampilan GUI Graph Analyzer](assets/screenshot.png) -->

---

## Troubleshooting

* **`ModuleNotFoundError: No module named 'tkinter'` (Pengguna Linux):**
  Di beberapa distro Linux (seperti Ubuntu/Debian), Tkinter perlu diinstal secara terpisah melalui package manager:
  ```bash
  sudo apt-get update
  sudo apt-get install python3-tk
  ```
* **Perintah `python` tidak dikenali:**
  Pastikan saat menginstal Python di Windows Anda mencentang opsi **"Add Python to PATH"**, atau coba jalankan dengan perintah `py graph_analyzer_gui.py`.
* **Peringatan "Format Salah" saat input:**
  Pastikan setiap baris memiliki tanda titik dua (`:`) pemisah antara simpul utama dan daftar tetangganya (contoh benar: `A: B, C`, contoh salah: `A B C`).
