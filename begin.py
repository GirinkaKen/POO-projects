class Personne:
    def __init__(self, nom, prenom, age):
        self.nom = nom 
        self.prenom = prenom
        self.age = age
    
    def parler(self):
        print(f"l'age de {self.nom} {self.prenom} est {self.age}")
    

p1 = Personne("Girinka", "kenny", 25)
p2 = Personne("irakoze", "eloge", 30)
p3 = Personne("irumva", "david", 40)


p1.parler()
p2.parler()
p3.parler()
