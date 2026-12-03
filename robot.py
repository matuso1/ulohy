def posun(x, y, prikaz):
    novy_x = x
    novy_y = y

    if prikaz == "P":
        novy_x = x + 1
    elif prikaz == "L":
        novy_x = x - 1
    elif prikaz == "D":
        novy_y = y + 1
    elif prikaz == "H":
        novy_y = y - 1

    if 0 <= novy_x <= 4 and 0 <= novy_y <= 4:
        return novy_x, novy_y
    return x, y


vstup = input("Zadaj príkazy (P, L, D, H) oddelené medzerou: ").strip().upper()
prikazy = vstup.split()

x, y = 0, 0

for p in prikazy:
    if p in ("P", "L", "D", "H"):
        x, y = posun(x, y, p)
        print(f"Príkaz {p} -> ({x}, {y})")
    else:
        print(f"Neznámy príkaz '{p}', ignorujem.")

print(f"Robot skončil na pozícii ({x}, {y}).")
