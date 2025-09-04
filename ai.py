import os
import re
import requests

# Konfigurasi
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "moonshotai/kimi-k2-instruct"

if not GROQ_API_KEY:
    print("Set dulu GROQ_API_KEY di environment.")
    exit()

# Input
nama_file = input("Nama file yang mau dibuat (contoh: login.html): ").strip()
deskripsi = input("Apa yang mau dibuat: ").strip()

# Validasi nama file
if not re.match(r'^[\w,\s-]+\.[A-Za-z0-9]+$', nama_file):
    print("Nama file tidak valid.")
    exit()

# Prompt (hanya kode)
prompt = f"""
Buatkan {deskripsi}.
Keluarkan hanya isi file yang valid sesuai ekstensi {nama_file}.
Jangan ada teks penjelasan, komentar di luar kode, atau kata pembuka/penutup.
"""

# Request ke Groq API
headers = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}
data = {
    "model": MODEL,
    "messages": [
        {"role": "system", "content": "Anda adalah super AI pembuat kode. Output hanya isi file sesuai format yang diminta.buat kode dengan sangat niat."},
        {"role": "user", "content": prompt}
    ],
    "temperature": 0.3,
    "max_tokens": 15000
}

response = requests.post(ENDPOINT, headers=headers, json=data)
response.raise_for_status()
hasil = response.json()["choices"][0]["message"]["content"]

# Bersihkan jika ada blok markdown
hasil = re.sub(r"^```[a-zA-Z0-9]*\n", "", hasil)  # hapus pembuka ```
hasil = re.sub(r"\n```$", "", hasil)  # hapus penutup ```

# Simpan file
with open(nama_file, "w", encoding="utf-8") as f:
    f.write(hasil)

print(f"File '{nama_file}' berhasil dibuat.")
