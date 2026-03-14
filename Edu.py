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

    def ajouter_etudiant_dans_classe(self, nom_classe, etudiant) :
        classe = self.trouver_classe(nom_classe)
        if  classe :
            classe.ajouter_etudiant(etudiant)
        else:
            print("classe non trouvée")
            

        
            

        
e1 = Etudiant("Girinka", 20, 1)
e2 = Etudiant("Irakoze", 22, 2)
e3 = Etudiant("Nishimwe", 23, 3)
e4 = Etudiant("irumva", 25, 4)

cl1 = Classe("7eme")
cl2 = Classe("8eme")
cl3 = Classe("9eme")

cl1.ajouter_etudiant(e1)
cl2.ajouter_etudiant(e2)
cl3.ajouter_etudiant(e3)

cl1.afficher_etudiants()
cl2.afficher_etudiants()
cl3.afficher_etudiants()

print("---------------------")

ecole = Ecole("Lycee Bujumbura")

ecole.ajouter_classe(cl1)
ecole.ajouter_classe(cl2)
ecole.ajouter_classe(cl3)


ecole.afficher_classes()

print("---------------------")

ecole.trouver_classe("8eme")

ecole.ajouter_etudiant_dans_classe("8eme", e4)

cl2.afficher_etudiants()
cl1.afficher_etudiants()

