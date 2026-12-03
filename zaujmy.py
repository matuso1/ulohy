vstup_A = input("Zadaj záujmy triedy A (oddelené čiarkou): ")
vstup_B = input("Zadaj záujmy triedy B (oddelené čiarkou): ")

A = {polozka.strip() for polozka in vstup_A.split(",") if polozka.strip()}
B = {polozka.strip() for polozka in vstup_B.split(",") if polozka.strip()}

print("Počet záujmov v A:", len(A))
print("Prienik (spoločné):", A & B)
print("Zjednotenie (všetky):", A | B)
print("Rozdiel (len v A):", A - B)
