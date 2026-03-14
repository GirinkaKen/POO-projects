class Produit:
    def __init__(self,nom, prix):
        self.nom = nom
        self.prix = prix
    
    def afficher(self):
        print(f"{self.nom} - {self.prix} BIF")

class Magasin:

    def __init__(self):
        self.produits = [ ]

    def ajouter_produit(self, produit):
        self.produits.append(produit)

    def afficher_produits(self):
        if not self.produits:
            print("aucun produit")
        else:
            for p in self.produits:
                p.afficher()

    def supprimer_produit(self,nom):
        for p in self.produits:
            if p.nom == nom :
                self.produits.remove(p)
                print("le produit supprime")
                return
        print("aucun produit trouve")
    def prix_total_produits(self):
        total = 0
        for p in self.produits:
            total += p.prix
        print(f"le prix total : {total} BIF")
    
    def rechercher_produit(self,nom):
        for p in self.produits:
            if p.nom == nom :
                print(p)
            return
        print("produit non trouvé")
        
    def nombre_total_produits(self):
        nombre_produits = len(self.produits)
        print(f"le nombre total des produits : {nombre_produits}")
     
    def produit_plus_cher(self):
        if not self.produits:
            print("aucun produit")
        plus_cher = self.produits[0]
        for p in self.produits[1:]:
            if p.prix > plus_cher.prix:
                plus_cher = p
        print(f"Produit le plus cher : {plus_cher.nom} - {plus_cher.prix} BIF")

                
    
            
magasin = Magasin()

while True:
    print("\n ----- MENU -----")
    print("1. Ajouter produit")
    print("2. Afficher produits:")
    print("3. Supprimer produit")
    print("4. Prix total")
    print("5. Rechercher produit")
    print("6. Nombre de produits")
    print("7. Produit le plus cher")
    print("8.Quitter")

    choix = int(input("choix: "))

    if choix == 1 :
        nom = input("Nom du produit: ")
        prix = int(input("Prix du produit: "))
        nouveau_produit = Produit(nom,prix)
        magasin.ajouter_produit(nouveau_produit)
    
    elif choix == 2 :
        magasin.afficher_produits()

    elif choix == 3 :
        nom = input("nom du produit a supprime: ")
        magasin.supprimer_produit(nom)
    elif choix == 4 :
        magasin.prix_total_produits()
    
    elif choix == 5 :
        nom = input("Nom du produit: ")
        magasin.rechercher_produit(nom)
    
    elif choix == 6 :
        magasin.nombre_total_produits()

    elif choix == 7 :
        magasin.produit_plus_cher()

    elif choix == 8 :
        print("MERCI POUR L'UTILISATION")
        break

    else:
        print("choix invalide")

