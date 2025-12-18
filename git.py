data_panen = {
    'lokasi1': {
        'nama_lokasi': 'Kebun A',
        'hasil_panen': {
            'padi': 1200,
            'jagung': 800,
            'kedelai': 500
        }
    },
    'lokasi2': {
        'nama_lokasi': 'Kebun B',
        'hasil_panen': {
            'padi': 1500,
            'jagung': 900,
            'kedelai': 450
        }
    },
    'lokasi3': {
        'nama_lokasi': 'Kebun C',
        'hasil_panen': {
            'padi': 1100,
            'jagung': 750,
            'kedelai': 600
        }
    },
    'lokasi4': {
        'nama_lokasi': 'Kebun D',
        'hasil_panen': {
            'padi': 1300,
            'jagung': 850,
            'kedelai': 550
        }
    },
    'lokasi5': {
        'nama_lokasi': 'Kebun E',
        'hasil_panen': {
            'padi': 1400,
            'jagung': 950,
            'kedelai': 480
        }
    }
}

#nomer1
for lokasi, detail in data_panen.items():
    print("Kode Lokasi :", lokasi)
    print("Nama Lokasi :", detail['nama_lokasi'])
    print("Hasil Panen:")
    for jenis, jumlah in detail['hasil_panen'].items():
        print(f"  {jenis} : {jumlah}")
    print("-" * 30)

#nomer2
hasilJagung = data_panen['lokasi2']['hasil_panen']['jagung']
print("Jumlah hasil panen jagung dari lokasi2 adalah:", hasilJagung)

#nomer3
namaLokasi3 = data_panen['lokasi3']['nama_lokasi']
print("Nama lokasi dari lokasi3 adalah:", namaLokasi3)

#nomer4
# Lokasi 1
padi_lokasi1 = data_panen['lokasi1']['hasil_panen']['padi']
kedelai_lokasi1 = data_panen['lokasi1']['hasil_panen']['kedelai']

# Lokasi 2
padi_lokasi2 = data_panen['lokasi2']['hasil_panen']['padi']
kedelai_lokasi2 = data_panen['lokasi2']['hasil_panen']['kedelai']

# Lokasi 3
padi_lokasi3 = data_panen['lokasi3']['hasil_panen']['padi']
kedelai_lokasi3 = data_panen['lokasi3']['hasil_panen']['kedelai']

# Lokasi 4
padi_lokasi4 = data_panen['lokasi4']['hasil_panen']['padi']
kedelai_lokasi4 = data_panen['lokasi4']['hasil_panen']['kedelai']

# Lokasi 5
padi_lokasi5 = data_panen['lokasi5']['hasil_panen']['padi']
kedelai_lokasi5 = data_panen['lokasi5']['hasil_panen']['kedelai']

hasil_padi = {}
hasil_kedelai = {}

for lokasi, detail in data_panen.items():
    hasil_padi[lokasi] = detail['hasil_panen']['padi']
    hasil_kedelai[lokasi] = detail['hasil_panen']['kedelai']


#nomer6
for lokasi, detail in data_panen.items():
    nama = detail['nama_lokasi']
    padi = detail['hasil_panen']['padi']
    jagung = detail['hasil_panen']['jagung']

    if padi > 1300 or jagung > 800:
        status = "Memerlukan perhatian khusus"
    else:
        status = "Kondisi baik"

    print(f"{nama} ({lokasi}) : {status}")


# Commit tambahan untuk keperluan riwayat Git


# Perubahan pada branch Baru
# Digunakan untuk latihan branching dan merging
