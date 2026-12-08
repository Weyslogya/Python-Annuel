from stockage import charger, sauvegarder
from config import annuaire
from func import (super_admin, ajouter_admin, ajouter_user, modifier_user, supprimer_user, rechercher_user, lister_users, lister_par_service, connexion, changer_pwd, reinitialiser_pwd, reinitialiser_pwd, deverrouiller_user, menu_admin, menu, menu_connexion, menu_super_admin)

charger()

if len(annuaire) == 0:
    print("Aucun utilisateur : création du premier compte Administrateur.")
    super_admin()
    sauvegarder()

choix_menu = ""
while choix_menu != "quitter":
    utilisateur = None
    while utilisateur is None:
        utilisateur = menu_connexion()
        if utilisateur == "quitter":
            break
    if utilisateur == "quitter":
        break

    if utilisateur.poste == "Super Administrateur":
        choix_menu = menu_super_admin(utilisateur)
    elif utilisateur.poste == "Administrateur":
        choix_menu = menu_admin(utilisateur)
    else:
        choix_menu = menu(utilisateur)
    
    sauvegarder() 
    
print("Fin de programme....")
