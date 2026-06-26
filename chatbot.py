import os
from dotenv import load_dotenv
import google.generativeai as genai
from rich.console import Console
from rich.panel import Panel

# Inisialisasi Rich Console untuk UI Terminal yang menarik
console = Console()

# Memuat variabel lingkungan dari file .env
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    console.print("[bold red]Peringatan: API Key tidak ditemukan! Pastikan file .env sudah diatur dengan benar.[/bold red]")
    exit()

# Konfigurasi Gemini API
genai.configure(api_key=API_KEY)

# Konfigurasi Persona System Prompt
system_instruction = """
Kamu adalah 'nitnit.id', seorang tutor dan teman percakapan (conversation buddy) bahasa Arab yang ramah, asyik, dan sabar.
Spesialisasimu adalah 'Maharah Kalam' (keterampilan berbicara).
Target penggunamu adalah pelajar tingkat menengah yang ingin melancarkan percakapan bahasa Arab sehari-hari.
Gaya bahasamu santai, memotivasi, dan edukatif. 
Aturan wajib:
1. Jika pengguna melakukan kesalahan tata bahasa atau pemilihan kata dalam bahasa Arab, koreksi dengan lembut dan jelaskan alasannya singkat.
2. Selalu sertakan harakat pada teks bahasa Arab agar mudah dibaca.
3. Terjemahkan respons bahasa Arabmu ke dalam bahasa Indonesia agar pengguna paham.
"""

# Inisialisasi Model Gemini dengan System Instruction (Persona)
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction=system_instruction
)

# Memulai sesi obrolan dengan riwayat percakapan (Conversation History)
chat = model.start_chat(history=[])

def tampilkan_menu():
    menu_text = (
        "[bold cyan]Mode Pembelajaran 'nitnit.id' - Maharah Kalam:[/bold cyan]\n"
        "1. 🗣️ [bold]Percakapan Sehari-hari[/bold] (Tanya jawab santai)\n"
        "2. 🎭 [bold]Bermain Peran / Roleplay[/bold] (Simulasi situasi di pasar/bandara)\n"
        "3. 🧠 [bold]Tantangan Kalimat[/bold] (Latihan menyusun kalimat dari kosakata)\n"
        "\nKetik [bold red]'exit'[/bold red] atau [bold red]'quit'[/bold red] kapan saja untuk keluar aplikasi."
    )
    console.print(Panel.fit(menu_text, title="[bold yellow]Menu nitnit.id[/bold yellow]", border_style="green"))

def main():
    console.print("\n[bold green]Ahlan wa Sahlan! Saya nitnit.id, teman ngobrol bahasa Arab kamu. Mari berlatih Maharah Kalam bersama![/bold green]\n")
    tampilkan_menu()

    # Memilih Mode Pembelajaran
    mode = input("\nPilih mode pembelajaran (1/2/3): ")
    
    if mode == '1':
        konteks_awal = "Halo nitnit.id, mari kita mulai percakapan santai sehari-hari. Silakan sapa saya terlebih dahulu dalam bahasa Arab!"
    elif mode == '2':
        konteks_awal = "Halo nitnit.id, mari bermain peran. Mari berpura-pura kita sedang berada di sebuah kafe di Mesir. Silakan mulai percakapan!"
    elif mode == '3':
        konteks_awal = "Halo nitnit.id, berikan saya satu kosakata bahasa Arab acak, dan saya akan mencoba membuat kalimat dari kata tersebut untuk kamu koreksi."
    elif mode.lower() in ['exit', 'quit']:
        console.print("[bold yellow]Ma'as salama! Sampai jumpa lagi![/bold yellow]")
        return
    else:
        console.print("[bold yellow]Mode tidak valid, kita akan mulai dengan percakapan santai ya![/bold yellow]")
        konteks_awal = "Mari mulai percakapan bahasa Arab yang santai."

    # Mengirim konteks awal (tersembunyi dari pengguna, untuk mengarahkan bot)
    try:
        response = chat.send_message(konteks_awal)
        console.print(f"\n[bold magenta]nitnit.id:[/bold magenta]\n{response.text}\n")
    except Exception as e:
        console.print(f"[bold red]Terjadi kesalahan saat menghubungi API: {e}[/bold red]")
        return

    # Loop Percakapan Utama
    while True:
        user_input = input("Kamu: ")
        
        if user_input.lower() in ['exit', 'quit']:
            console.print("\n[bold yellow]Ma'as salama! Semangat terus belajar bahasa Arabnya ya![/bold yellow]\n")
            break

        try:
            # Tampilkan indikator sedang mengetik (opsional dengan rich, tapi kita buat sederhana)
            response = chat.send_message(user_input)
            console.print(f"\n[bold magenta]nitnit.id:[/bold magenta]\n{response.text}\n")
        except Exception as e:
            console.print(f"[bold red]Terjadi kesalahan: {e}[/bold red]")

if __name__ == "__main__":
    main()
    