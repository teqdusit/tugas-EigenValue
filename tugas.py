# --- 1. DEFINISI MATRIKS DAN VEKTOR AWAL ---
# Matriks A ukuran 2x2
A = [
    [4, 1],
    [1, 3]
]

# Vektor tebakan awal x0
x = [1.0, 1.0]

print("Matriks A:")
print(f"[{A[0][0]}, {A[0][1]}]")
print(f"[{A[1][0]}, {A[1][1]}]")
print(f"Vektor awal x0: {x}\n")
print("-" * 50)
print(f"{'Iterasi':<10}{'Nilai Eigen (λ)':<20}{'Vektor Eigen [x1, x2]':<20}")
print("-" * 50)

# --- 2. PROSES ITERASI SEBANYAK 10 KALI ---
for iterasi in range(1, 11):
    # a. Perkalian Matriks A dengan Vektor x (y = A * x)
    y0 = A[0][0] * x[0] + A[0][1] * x[1]
    y1 = A[1][0] * x[0] + A[1][1] * x[1]
    
    # b. Mencari nilai mutlak terbesar sebagai estimasi Nilai Eigen (lambda)
    abs_y0 = y0 if y0 >= 0 else -y0
    abs_y1 = y1 if y1 >= 0 else -y1
    
    if abs_y0 >= abs_y1:
        nilai_eigen = y0
    else:
        nilai_eigen = y1
        
    # c. Normalisasi Vektor x untuk iterasi berikutnya (x = y / lambda)
    x[0] = y0 / nilai_eigen
    x[1] = y1 / nilai_eigen
    
    # d. Cetak hasil setiap iterasi dengan pembulatan 4 angka di belakang koma
    print(f"{iterasi:<10}{nilai_eigen:<20.4f}[{x[0]:.4f}, {x[1]:.4f}]")

print("-" * 50)