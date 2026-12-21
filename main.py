from stockage import charger, sauvegarder
from func import connexion,menu_admin

charger()

print("=== Espace d'administration (accès réservé aux admnistrateurs) ===")
print("Tapez 'quitter' comme login pour fermer le programmme.")

while True:
    utilisateur = connexion()
    sauvegarder()
    if utilisateur == "quitter":
        break
    if utilisateur is not None:
        menu_admin(utilisateur)
        sauvegarder()

print("Fin de programme....")