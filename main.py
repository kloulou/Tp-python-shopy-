def affiche():
    print("==========================================")
    print(                      "||   ||"             )
    print(                      "||===||"             )
    print(                      "||   ||"             )                   
    print("==========================================")

def afficher_menu(option):
    print("-----Menu principal🍽️-----")
    print("1-Menu du jour🍔")
    print("2-supprimer un plat du panier🗑️")
    print("3-Lister tous les plats du panier avec la quantité📋")
    print("4- Vider le panier🗑️")
    print("5-Affficher la facture🧾")
    print("6-Quitte la page du restau🚶‍➡️")
    
   

option=0
# affichage de l'interphase
affiche()
afficher_menu(option)

option=input("Choisissez une option du menu: ")

while (not option.isdigit() or int(option) <  1 or int(option) >  6):
    print("erruuur entre une bonne valeur")
    afficher_menu(option)
    option=input("Choisissez une option du menu: ")

menu=[{"nom":"mafé poulet","prix":1500},
      {"nom":"Yassa poulet","prix":2500},
      {"nom":"Pastel","prix":1500},
      {"nom":"tô","prix":2000},
      {"nom":"Dibi","prix":3000},
    ]
if option ==1:
    print("----------Menu du jour---------")
    print(menu["nom"])
    print(f"le prix du {menu["prix"]}")
basket=[]
quantity=0








