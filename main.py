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

<<<<<<< HEAD
    if utilisateur.role == "Administrateur":
=======
    if utilisateur.poste == "Super Administrateur":
        choix_menu = menu_super_admin(utilisateur)
    elif utilisateur.poste == "Administrateur":
>>>>>>> c5765a03fd9159245825224f6287a2a7e766fb2a
        choix_menu = menu_admin(utilisateur)
    else:
        choix_menu = menu(utilisateur)
    
    sauvegarder() 
    
print("Fin de programme....")
