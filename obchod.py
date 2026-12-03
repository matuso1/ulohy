ceny = []

while True:
    vstup = input("Zadaj cenu (alebo 'koniec'): ").strip()
    if vstup.lower() == "koniec":
        break
    try:
        # Podpora desatinnej čiarky aj bodky
        cena = float(vstup.replace(",", "."))
        ceny.append(cena)
    except ValueError:
        print("Neplatná cena, skús znova alebo napíš 'koniec'.")

sucet = 0
for cena in ceny:
    sucet += cena

if sucet > 20:
    sucet = sucet * 0.9

print(f"Spolu: {sucet:.2f}")
