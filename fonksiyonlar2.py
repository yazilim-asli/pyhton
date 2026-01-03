def faktoriyel(n):
    sonuc = 1
    for i in range(1,n+1):
        sonuc*=i
    return sonuc

sayi = int(input("Sayı girin:"))
print(sayi, "sayısının faktöriyeli", faktoriyel(sayi))