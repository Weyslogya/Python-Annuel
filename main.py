from func import (ajouter_user, modifier_user, supprimer_user, rechercher_user, lister_users, lister_par_service, connexion, changer_pwd, reinitialiser_pwd, reinitialiser_pwd,deverouiller_user)

print("===== Gestion des utilisateurs de l'hôpital =====")

while True:
    print("\n---------- MENU ----------")
    print("1 - Ajouter un utilisateur")
    print("2 - Modifier un utilisateur")
    print("3 - Supprimer un utilisateur")
    print("4 - Rechercher un utilisateur")
    print("5 - Lister tous les utilisateurs")
    print("6 - Lister par service")
    print("7 - Se connecter (test)")
    print("8 - Changer de mot de passe")
    print("9 - Réinitialiser un mot de passe")
    print("10 - Déverouiller un compte (admin)")
    print("0 - Quitter")
    try:
        choix = int(input("Votre choix : "))
    except ValueError:
        print("Erreur : saisir un nombre!")
        continue
    
    if choix == 1:
        ajouter_user()
    elif choix == 2:
        modifier_user()
    elif choix == 3:
        supprimer_user()
    elif choix == 4:
        rechercher_user()
    elif choix == 5:
        lister_users()
    elif choix == 6:
        lister_par_service()
    elif choix == 7:
        connexion()
    elif choix == 8:
        changer_pwd()
    elif choix == 9:
        reinitialiser_pwd()
    elif choix == 10:
        deverrouiller_user()
    elif choix == 0:    
        print("Fin du programme....")
        break
    else:
        print("Choix non valide!") 
