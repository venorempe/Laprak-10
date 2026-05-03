def cari_tiga_terbaik(angka_list):
    angka_list.sort(reverse=True)
    
    tiga_terbaik = angka_list[:3]
    
    return tiga_terbaik

data = [12, 45, 7, 89, 34, 100, 23, 67]
hasil = cari_tiga_terbaik(data)

print(f"List awal: {data}")
print(f"3 Bilangan terbaik: {hasil}")