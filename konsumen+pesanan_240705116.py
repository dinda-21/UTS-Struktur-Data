# Program Antrian Restoran (Queue Pengunjung Kafe)

class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        else:
            return None

    def is_empty(self):
        return len(self.items) == 0

    def tampilkan(self):
        if self.is_empty():
            print("Tidak ada pelanggan yang menunggu.")
        else:
            print("Pelanggan yang sedang menunggu:", end=" ")
            for item in self.items:
                print(item, end=" ")
            print()


# Program utama
antrian = Queue()
pesanan_selesai = []  # Menyimpan nama dan pesanan pelanggan

print("--------------------------------------------------")
print("======= Selamat Datang di Cafe Doulyy ᵔ ᵕ ᵔ ======")
print("--------------------------------------------------")
print("     Berikut Daftar Menu yang Kami Sediakan !!!   ")
print("--------------------------------------------------")
print("1. Kopi Susu Spesial Doulyy")
print("2. Rice Bomb")
print("3. Oatmeal Pizza Base")
print("4. Chill Burger 404")
print("5. Chicken Pop Hypebeast")

jumlah = int(input("\njumlah coustomer douly hari ini = "))

# Input data pelanggan
for i in range(1, jumlah + 1):
    nama = input(f"coustomer {i} = ")
    antrian.enqueue(nama)

print("\nDaftar coustomer yang sedang menunggu:")
antrian.tampilkan()

# Simulasi pelayanan pelanggan
while not antrian.is_empty():
    keluar = antrian.dequeue()
    print(f"\nSekarang giliran {keluar} untuk memesan.")
    pesanan = input("Menu yang dipesan: ")
    print(f"Pesanan atas nama {keluar}: {pesanan}.")
    pesanan_selesai.append((keluar, pesanan))

    # Tampilkan sisa antrian
    print("\njumlah customer yang menunggu:")
    antrian.tampilkan()

# Setelah semua selesai
print("\n=== Daftar Pesanan Hari Ini ===")
for nama, pesanan in pesanan_selesai:
    print(f"{nama} - {pesanan}")

print("\nSemua pelanggan sudah dilayani. Terima kasih telah berkunjung!")