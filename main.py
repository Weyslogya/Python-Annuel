from stockage import charger, sauvegarder
from config import annuaire
from func import (premier_admin, ajouter_user, modifier_user, supprimer_user, rechercher_user, lister_users, lister_par_service, connexion, changer_pwd, reinitialiser_pwd, reinitialiser_pwd,deverouiller_user, menu_admin, menu)

charger()

if len(annuaire) == 0:
    print("Aucun utilisateur : création du premier compte Administrateur.")
    premier_admin()
    sauvegarder()

choix_menu = ""
while choix_menu != "quitter":
    utilisateur = None
    while utilisateur is None:
        utilisateur = connexion()
        sauvegarder()

    if utilisateur.poste == "Administrateur":
        choix_menu = menu_admin(utilisateur)
    else:
        choix_menu = menu(utilisateur)
print("Fin de programme....")


