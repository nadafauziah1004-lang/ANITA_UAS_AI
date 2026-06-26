# 🤖 nitnit.id - Chatbot Pembelajaran Bahasa Arab (Maharah Kalam)

**nitnit.id** adalah sebuah chatbot berbasis *Artificial Intelligence* (AI) yang dirancang khusus sebagai teman percakapan virtual (Conversation Buddy) untuk melatih keterampilan berbicara bahasa Arab (*Maharah Kalam*). Chatbot ini dibangun menggunakan Python dan terintegrasi dengan Google Gemini API.

## 👤 Informasi Mahasiswa
* **Nama:** (Isi dengan Nama Lengkap)
* **NIM:** (Isi dengan NIM)
* **Program Studi:** Pendidikan Bahasa Arab
* **Semester:** 6

## 🎯 Spesifikasi Chatbot
* **Nama Persona:** nitnit.id
* **Maharah (Keterampilan):** Kalam (Berbicara / Percakapan)
* **Level Pengguna:** Menengah (Intermediate)
* **Alasan Pemilihan:** Maharah Kalam seringkali menjadi tantangan karena pelajar jarang memiliki teman untuk praktik langsung. nitnit.id hadir sebagai solusi teman obrolan yang tidak menghakimi, sabar mengoreksi tata bahasa, dan memfasilitasi latihan percakapan kapan saja.

## 🛠️ Layanan API yang Digunakan
Proyek ini menggunakan **Google Gemini API** (`gemini-1.5-flash`) karena kemampuannya yang sangat baik dalam memahami konteks bahasa, memberikan respons multi-bahasa (Arab dan Indonesia), serta menyertakan harakat pada teks bahasa Arab.

## ✨ Fitur-fitur
1. **Antarmuka Terminal Interaktif:** Menggunakan library `rich` untuk tampilan teks berwarna yang memanjakan mata.
2. **Konteks Memori (Conversation History):** nitnit.id mengingat alur percakapan sebelumnya dalam satu sesi obrolan.
3. **3 Mode Pembelajaran:**
   - 🗣️ **Percakapan Sehari-hari:** Obrolan santai tanpa batasan topik.
   - 🎭 **Bermain Peran (Roleplay):** Simulasi percakapan di tempat umum (misal: Kafe, Bandara).
   - 🧠 **Tantangan Kalimat:** Latihan merangkai kalimat dari kosakata yang diberikan.
4. **Koreksi Otomatis:** Memberikan evaluasi lembut jika terdapat kesalahan kaidah atau pemilihan kata.
5. **Navigasi Mudah:** Perintah `exit` atau `quit` untuk mengakhiri sesi.

## 🚀 Cara Instalasi dan Menjalankan Aplikasi

### Persyaratan Sistem
* Python versi 3.8 atau lebih baru.
* Akun Google untuk mendapatkan API Key dari [Google AI Studio](https://aistudio.google.com/app/apikey).

### Langkah-langkah Instalasi
1. **Clone repositori ini:**
   ```bash
   git clone [https://github.com/username-anda/nama-repositori.git](https://github.com/username-anda/nama-repositori.git)
   cd nama-repositori
   