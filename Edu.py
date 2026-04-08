class Etudiant :
    def __init__(self, nom, age, matricule):
        self.nom = nom 
        self.age = age
        self.matricule = matricule
    
    def etudiant_infos(self):
        print(f"nom: {self.nom} age: {self.age} matricule: {self.matricule}")

class Classe:
    def __init__(self, nom_classe):
        self.nom_classe = nom_classe
        self.liste_etudiants = [ ]

    def afficher_classes(self):
        print(f"{self.nom_classe}")

    def ajouter_etudiant(self, etudiant):
        self.liste_etudiants.append(etudiant)

    def afficher_etudiants(self):
        print(f"classe: {self.nom_classe}")
        print("---------------------")
        if not self.liste_etudiants:
            print("aucun etudiant")
        
        else:
            for etudiant in self.liste_etudiants:
                etudiant.etudiant_infos()
    

class Ecole :
    def __init__(self, nom_ecole):
        self.nom_ecole = nom_ecole
        self.classes = [ ]

    def ajouter_classe(self,classe):
        self.classes.append(classe)
    
    def afficher_classes(self):
        print(f"Ecole: {self.nom_ecole}")
        if not self.classes:
            print("aucun classes")
        else:
            print("Classes disponibles :")
            for classe in self.classes:
                classe.afficher_classes()

    def trouver_classe(self,nom_classe):
        for classe in self.classes:
            if classe.nom_classe == nom_classe :
                return classe 
        return None
    
    def afficher_etudiants_classe(self, nom_classe):
        classe = self.trouver_classe(nom_classe)
        if classe :
            classe.afficher_etudiants()
        else :
            print("classe non trouvée")


    def ajouter_etudiant_dans_classe(self, nom_classe, etudiant) :
        classe = self.trouver_classe(nom_classe)
        if  classe :
            classe.ajouter_etudiant(etudiant)
        else:
            print("classe non trouvée")

    def rechercher_etudiant(self , nom):
        trouve = False
        for classe in self.classes:
            for etudiant in classe.liste_etudiants:
                if etudiant.nom == nom :
                    etudiant.etudiant_infos()
                    print(f"classe: {classe.nom_classe}")
                    trouve = True
        if not trouve :
            print("Etudiant non trouve")

    def supprimer_etudiant(self, nom):
        for classe in self.classes:
            for etudiant in classe.liste_etudiants:
                if etudiant.nom == nom :
                    classe.liste_etudiants.remove(etudiant)
                    print(f"Etudiant supprime de la classe {classe.nom_classe}")
                    return
        print("Etudiant non Trouve !!!")

    
    def sauvegarder(self):
        fichier = open("ecole.txt", "w")
        for classe in self.classes:
            for etudiant in classe.liste_etudiants:
                ligne = f"{classe.nom_classe},{etudiant.nom},{etudiant.age},{etudiant.matricule}\n"
                fichier.write(ligne)
        fichier.close()

    def charger(self):
        try:
            fichier = open("ecole.txt", "r")
            for ligne in fichier:
                ligne = ligne.strip()
                data = ligne.split(",")
                nom_classe = data[0]
                nom = data[1]
                age = int(data[2])
                matricule = int(data[3])
                classe = self.trouver_classe(nom_classe)
                
                if not classe:
                    classe = Classe(nom_classe)
                    self.ajouter_classe(classe)
                    
                etudiant = Etudiant(nom, age, matricule)
                classe.ajouter_etudiant(etudiant)
                    
            fichier.close()
        except FileNotFoundError:
            print("Aucune sauvegarde trouvée")
            
ecole = Ecole("Lycee Bujumbura")
ecole.charger()

while True :
    print("\n ----- MENU -----")
    print("1. Ajouter classe")
    print("2. Ajouter étudiant")
    print("3. Afficher classes")
    print("4. Afficher étudiants d'une classe")
    print("5. Rechercher étudiant")
    print("6. Supprimer étudiant")
    print("7. Quitter")

    choix = input("ENTREZ VOTRE CHOIX: ")

    if choix == "1" :
       nom_classe = input("Entrez le nom de la classe: ")
       nouveau_classe = Classe(nom_classe)
       ecole.ajouter_classe(nouveau_classe)

    elif choix == "2" :
        nom_etudiant = input("Entrez le nom de l'etudiant: ")
        age = int(input("Entrez l'age de l'etudiant: "))
        matricule = int(input("Entrez matricule de l'etudiant: "))
        nom_classe = input("Entrez le nom de la classe: ")
        nouveau_etudiant = Etudiant(nom_etudiant, age, matricule)
        ecole.ajouter_etudiant_dans_classe(nom_classe, nouveau_etudiant)

    elif choix == "3" :
        ecole.afficher_classes()
    
    elif choix == "4" :
        nom_classe = input("Entrez le nom de la classe: ")
        ecole.afficher_etudiants_classe(nom_classe)

    elif choix == "5" :
        nom = input("Entrez le nom de l'etudiant a recherche: ")
        ecole.rechercher_etudiant(nom)

    elif choix == "6" :
        nom = input("Entrez le nom de l'etudiant a supprimer:  ")
        ecole.supprimer_etudiant(nom)
    
    elif choix == "7" :
        ecole.sauvegarder()
        print("Données sauvegardées")
        print("MERCI POUR L'UTILISATION")
        break
    else: 
        print("choix invalide")