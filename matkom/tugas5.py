saldo_awal = 10_000_000
bunga = [0.05, 0.04, 0.06, 0.05]

saldo_akhir = saldo_awal
for r in bunga:
    saldo_akhir = (1 + r)

print("Saldo akhir setelah 4 tahun:", saldo_akhir)