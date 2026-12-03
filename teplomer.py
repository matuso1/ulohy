def priemer(zoznam):
    if len(zoznam) == 0:
        return 0
    return sum(zoznam) / len(zoznam)


teploty = []

while True:
    vstup = input("Zadaj teplotu (alebo 'x' pre koniec): ").strip()
    if vstup.lower() == "x":
        break
    try:
        teploty.append(float(vstup))
    except ValueError:
        print("zadaj číslo alebo 'x'.")

if len(teploty) > 0:
    najvyssia = teploty[0]
    najnizsia = teploty[0]
    pocet_nad_25 = 0

    for t in teploty:
        if t > najvyssia:
            najvyssia = t
        if t < najnizsia:
            najnizsia = t
        if t > 25:
            pocet_nad_25 += 1

    print(f"Najvyššia teplota: {najvyssia} °C")
    print(f"Najnižšia teplota: {najnizsia} °C")
    print(f"Počet dní nad 25 °C: {pocet_nad_25}")
    print(f"Priemerná teplota: {priemer(teploty):.2f} °C")
else:
    print("Nebola zadana teplota.")
