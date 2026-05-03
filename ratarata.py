def hitung_rata_rata():
    angka_list = []
    
    print("Masukkan angka satu per satu. Ketik 'done' untuk melihat rata-rata.")
    
    while True:
        input_user = input("Masukkan angka: ")
        
        if input_user.lower() == "done":
            break
        
        try:
            bilangan = float(input_user)
            angka_list.append(bilangan)
        except ValueError:
            print("Input tidak valid! Masukkan angka atau ketik 'done'.")
    
    if len(angka_list) > 0:
        rata_rata = sum(angka_list) / len(angka_list)
        print("-" * 30)
        print(f"Daftar angka: {angka_list}")
        print(f"Rata-ratanya adalah: {rata_rata}")
    else:
        print("Tidak ada angka yang dimasukkan.")

hitung_rata_rata()