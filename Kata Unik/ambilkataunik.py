import string

def ambil_kata_unik(nama_file):
    try:
        with open(nama_file, 'r', encoding='utf-8') as file:
            isi_teks = file.read()
            
            isi_teks = isi_teks.lower()
            
            isi_teks = isi_teks.translate(str.maketrans('', '', string.punctuation))
            
            daftar_kata = isi_teks.split()
            
            kata_unik = sorted(set(daftar_kata))
            
            print(f"Berhasil membaca file: {nama_file}")
            print(f"Ditemukan {len(kata_unik)} kata unik.\n")
            print("Daftar kata unik:")
            print(kata_unik)
            
    except FileNotFoundError:
        print("Error: File tidak ditemukan. Pastikan nama file dan lokasinya benar.")

ambil_kata_unik('C:/Users/MyBook Hype/OneDrive/เอกสาร/Tugas Veno/laprak10/Laprak-10/artikel.txt')