groupe=int(input("ombre de personne dans votre groupe : "))
prix_reduits = []
for i in range(groupe):
    age = int(input(f"Age personne n°[{i+1}] : "))
    if age < 18:
        reduction = 0.5
    elif 18 <= age < 26:
        reduction = 0.3
    elif 26 <= age <= 64:
        reduction = 0.1
    else:
        reduction = 0.4
    prix_final = 1000 * (1 - reduction)
    prix_reduits.append(prix_final)

montant_total = sum(prix_reduits)
print("\nPrix des billets individuels :", prix_reduits)
print("Montant total pour le groupe :", montant_total)

