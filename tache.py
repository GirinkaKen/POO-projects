class Tache:
    def __init__(self, titre):
        self.titre = titre
        self.terminee = False

    def terminer(self):
        self.terminee = True

    def afficher(self, ):
        statut = "termine" if self.terminee else "non termine"
        print(f"{self.titre} {statut}")


class TodoList:
    def __init__(self):
        self.taches = [ ]

    def ajouter_tache(self, titre):
        tache = Tache(titre)
        self.taches.append(tache)

    def afficher_taches(self):
        for tache in self.taches:
            tache.afficher()

    def terminer_tache(self, i):
        self.taches[i].terminer()


todo = TodoList()

todo.ajouter_tache("Apprendre Python")
todo.ajouter_tache("Faire exercice POO")

todo.afficher_taches()

todo.terminer_tache(1)

print("\nAprès avoir terminé une tâche :")
todo.afficher_taches()
        


















# class Tache:
#     def __init__(self, titre):
#         self.titre = titre
#         self.terminee = False

#     def terminer(self):
#         self.terminee = True

#     def afficher(self):
#         statut = "Terminée" if self.terminee else "Non terminée"
#         print(f"{self.titre} - {statut}")


# class TodoList:
#     def __init__(self):
#         self.taches = []

#     def ajouter_tache(self, titre):
#         tache = Tache(titre)
#         self.taches.append(tache)

#     def afficher_taches(self):
#         for tache in self.taches:
#             tache.afficher()

#     def terminer_tache(self, index):
#         self.taches[index].terminer()


# todo = TodoList()

# todo.ajouter_tache("Apprendre Python")
# todo.ajouter_tache("Faire exercice POO")

# todo.afficher_taches()

# todo.terminer_tache(1)

# print("\nAprès avoir terminé une tâche :")
# todo.afficher_taches()