from stockage import sauvegarder
from  config import annuaire, SERVICES, SITES
from user import User
from mdp import  generer_pwd, generer_salt, hasher_pwd, verif_pwd, pwd_valide

ROLES_CREABLES_ADMIN = ["salarie"]
ROLES_CREABLE_SUPER = ["admin", "salaries"]

def  generer_login(nom, prenom):
    """ Login = 1re lettre du prenom + nom en minuscules. Si déjà pris, on ajoute une lettre """
    base = (prenom[0]+ "." + nom).lower()
    login = base
    numero = 1
    while login in annuaire:
        login = base + str(numero)
        numero += 1
    return login
    
def saisir_non_vide(message):
    """ Redemande la saisie tant que la valuer est vide """
    while True:
        valeur = input(message).strip()
        if valeur == "":
            print("La valeur ne peut pas être vide !")
        else:
            return valeur
            
def choisir_dans_liste():
    print(titre)
    while True:
        for i in range (len(liste)):
            print(" ", i + 1, "-", liste[i])
        try:
            choix = int(input("Votre choix : "))
            if choix < 1 or choix > len(liste):
                raise ValueError
            return liste[choix - 1]
        except ValueError:
            print("Choix non validee !")

### ------------ Droits ------------

def peut_voir(admin, cible):
    return admin.est_superadmin() or cible.get_site() == admin.get_site()

def peut_gerer(admin, cible):
    if admin.est_superadmin():
        return True
    return cible.get_site() == admin.get_site() and not cible.est_admin()

def admin_du_site(site):
    for u in annuaire.values():
        if u.get_site() == site and u.est_admin():
            return u
        return None 
            
def demander_login(admin):
    """ Demande un login et retourne l'objet User correspondant (ou None) """
    login = input("Login de l'utilisateur : ").strip().lower()
    if login in annuaire and peut_voir(admin, annuaire[login]):
        return annuaire[login]
    
    print("Utilisateur introuvable!")
    return None

def demander_login_gerable(admin):
    user = demander_login(admin)
    if user is not None and not peut_gerer(amin, user):
        print("Vous n'avez pas les droits sur ce compte.")
        return None
    return user

### ------------ Gestion des utilisateurs ------------

def choisir_role(admin, site):
    if not admin.est_superadmin():
        return chosir_dans_ liste("Choisir le rôle :", ROLES_CREABLE_ADMIN)
    while True:
        role = chioisir_dabs_liste("Choisir le rôle :", ROLES_CREABLE_SUPER)
        if role == "admin" and admin_du_site(site) is not None:
            print("Le site ", site " a déjà un administrateur :", admin_du_site(site).get_login())
        else:
            return role

def ajouter_user():
    nom = saisir_non_vide("Nom : ").upper()
    prenom = saisir_non_vide("Prenom : ").capitalize()
    service = choisir_dans_liste("Choisir le service :", SERVICES)
    if admin.est_superadmin():
        site = choisir_dans_liste("Choisir le site :", SITES)
    else:
        site = adin.get_site()
    role = choisir_role(admin, site)

    login = generer_login(nom, prenom)
    pwd = generer_pwd(10)
    salt = generer_salt()
    annuaire[login] = User(login, nom, prenom, service, site, role, hasher_pwd(pwd_salt), salt, True)
    sauvegarder()
    print("===> Utilisateur créé !")
    print("    Login : ", login)
    print("    Mot de passe temporaire ===>", pwd, "<=== (à communiquer, il n'est pas stocké en clair)")
    
def modifier_user():
    user = demander_login()
    if user is not None:
        print("1 - Modifier le nom")
        print("2 - Modifier le prénom")
        print("3 - Modifier le service")
        choix = input("Votre choix : ")
        try:
            if choix == "1":
                user.set_nom(input("Nouveau nom : ").strip().upper())
            elif choix == "2":
                user.set_prenom(input("Nouveau prenom : ").strip().capitalize())
            elif choix == "3":
                user.set_service(choisir_service())
            else:
                print("Choix non validée!")
        except ValueError as e:
            print(e)
    sauvegarder()
            
def supprimer_user():
    user = demander_login()
    if user is not None:
        confirmer = input("Supprimer " + user.get_login() + " ? (o/n) : ")
        if confirmer.lower() == "o":
            del annuaire[user.get_login()]
            print("Utilisateur supprimé.")
        else:
            print("Suppression annulée")
    else:
        print("Utilisateur introuvable.")
    sauvegarder()

def supprimer_admin():
    user = demander_login()

    if user is not None:
        if user.poste == "Administrateur":
            confirmer = input("Supprimer " + user.get_login() + " ? (o/n) : ")
            if confirmer.lower() == "o":
                del annuaire[user.get_login()]
                print("Utiliateur supprimé.")
            else:
                print("Suppression annulée.")
        else:
            print("L'utilisateur n'est pas un administrateur")
    sauvegarder()
        
def rechercher_user():
    mot = input("Nom (ou début du nom) à rechercher : ").strip().upper()
    trouve = False
    for login in annuaire:
        if annuaire[login].get_nom().startswith(mot):
            annuaire[login].afficher_user()
            trouve = True
    if not trouve:
        print("Aucun résultat.")
        
def lister_users():
    if len(annuaire) == 0:
        print("L'annuaire est vide.")
    else:
        print("Nombre d'utilisateurs :", len(annuaire))
        for login in sorted(annuaire):
            annuaire[login].afficher_user()
            
def lister_par_service():
    """ Affiche les membres de chaque groupe """
    for service in SERVICES:
        print("\n== Service", service, "==")
        vide = True
        for login in sorted(annuaire):
            if annuaire[login].get_service() == service:
                print(" -", login, "(", annuaire[login].get_prenom(), annuaire[login].get_nom(), ")")
                vide = False
        if vide:
            print(" (aucun membre)")
            
def connexion():
    """ Ouverture de session : 3 essais maximum, puis le compte est verrouillé """
    user = demander_login()
    if user is None:
        return None

    if user.verrouille:
        print("Compte verrouillé! Contactez l'Administrateur.")
        return None

    pwd = getpass("Mot de passe : ")
    if verif_pwd(user, pwd):
        user.essais = 0 
        print("==> Connexion réussie, bienvenue", user.get_prenom(), user.get_nom(), "!")

        if user.premiere_connexion:
            print("Vous devez changez votre mot de passe.")
            changer_pwd(user)
        return user
    
    user.essais += 1
    getpass("Mot de passe incorrect. Essai", user.essais, "/3")
    if user.essais >= 3:
        user.verrouille = True
        print("Trop d'échecs : le compte", user.get_login(), "est VERROUILLE.")
    return None

def changer_pwd(user):
    """ Changement de mot de passe par l'utilisateur (il doit connaître l'ancien) """
    ancien = getpass("Ancien mot de passe : ")
    if verif_pwd(user, ancien):
        nouveau = getpass("Nouveau mot de passe (8 car. min, 1 majuscule, 1 minuscule, 1 chiffre) : ")
        if pwd_valide(nouveau):
            user.set_pwd(nouveau)
            user.premiere_connexion = False
            print("Mot de passe modifié.")
        else:
            print("Mot de passe trop faible, il n'a pas été modifié.")
    else:
        print("Ancien mot de passe incorrect.")
            
def reinitialiser_pwd():
    """ Action de l'administrateur : nouveau mot de passe aléatoire """
    user = demander_login()
    if user is not None:
        pwd = generer_pwd(10)
        user.set_pwd(pwd)
        print("Nouveau mot de passe temporaire :", pwd)
        
def deverrouiller_user():
    user = demander_login()
    if user is not None:
        if user.verrouille:
            user.verrouille = False
            user.essais = 0 
            print("Le compte est déverouillé.")
        else:
            print("Ce compte n'est pas verrouillé.")

def super_admin():
    nom = saisir_non_vide("Nom : ").upper()
    prenom = saisir_non_vide("Prenom : ").capitalize()
    login = generer_login(nom, prenom)

    while True:
        pwd = input("Choisir un mot de passe fort : ")
        if not pwd_valide(pwd):
            print("Mot de passe trop faible.")
        elif pwd != input("Confirmer le mot de passe : "):
            print("Les mot de passe ne correspondent pas.")
        else:
            break
    
    salt = generer_salt()
    admin = User(login ,nom, prenom, "IT", hasher_pwd(pwd, salt), salt, "Super Administrateur", False)
    annuaire[login] = admin
    print("Compte administrateur créé. Login : ", login)

def ajouter_admin():
    nom = saisir_non_vide("Nom : ").upper()
    prenom = saisir_non_vide("Prenom : ").upper()
    login = generer_login(nom, prenom)
    pwd = generer_pwd(12)
    salt = generer_salt()
    admin = User(login, nom, prenom, "IT", hasher_pwd(pwd, salt), salt, "Administrateur", True)
    annuaire[login] = admin
    print("Compte administratuer créé. Login : ", login)
    print(" Mot de passe temporaire :", pwd, "(à communiquer à l'utilisateur, non stockée en clair)") 

def menu_connexion():
    while True:
        print("1 - Se connecter    ")
        print("2 - Quitter    ")
	
        try:
            choix = int(input("Votre choix : "))
        except ValueError:
            print("Erreur : saisir un nombre!")
            continue
	
        if choix == 1:
            user = connexion()
            return user
        elif choix == 2:
            return "quitter"
        else:
            print("Choix non valide!")	 

def menu_super_admin(utilisateur):
    while True:
        print("\n---------- MENU ----------")
        print("1 - Ajouter un administrateur")
        print("2 - Supprimer un administratreur")
        print("3 - Ajouter un utilisateur")
        print("4 - Modifier un utilisateur")
        print("5 - Supprimer un utilisateur")
        print("6 - Rechercher un utilisateur")
        print("7 - Lister tous les utilisateurs")
        print("8 - Lister par service")
        print("9 - Changer de mot de passe")
        print("10 - Réinitialiser un mot de passe")
        print("11 - Déverouiller un compte (admin)")
        print("0 - Déconnecter")
        
        try:
            choix = int(input("Votre choix : "))
        except ValueError:
            print("Erreur : saisir un nombre!")
            continue
        if choix == 1:
            ajouter_admin()
        elif choix == 2:
            supprimer_admin()
        elif choix == 3:
            ajouter_user()
        elif choix == 4:
            modifier_user()
        elif choix == 5:
            supprimer_user()
        elif choix == 6:
            rechercher_user()
        elif choix == 7:
            lister_users()
        elif choix == 8:
            lister_par_service()
        elif choix == 9:
            changer_pwd(utilisateur)
        elif choix == 10:
            reinitialiser_pwd()
        elif choix == 11:
            deverrouiller_user()
        elif choix == 0:    
            print("Déconnexion....")
            break
        else:
            print("Choix non valide!")
        sauvegarder()

def menu_admin(utilisateur):
    while True:
        print("\n---------- MENU ----------")
        print("1 - Ajouter un utilisateur")
        print("2 - Modifier un utilisateur")
        print("3 - Supprimer un utilisateur")
        print("4 - Rechercher un utilisateur")
        print("5 - Lister tous les utilisateurs")
        print("6 - Lister par service")
        print("7 - Changer de mot de passe")
        print("8 - Réinitialiser un mot de passe")
        print("9 - Déverouiller un compte (admin)")
        print("0 - Déconnecter")
        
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
            changer_pwd(utilisateur)
        elif choix == 8:
            reinitialiser_pwd()
        elif choix == 9:
            deverrouiller_user()
        elif choix == 0:    
            print("Déconnexion....")
            break
        else:
            print("Choix non valide!")
        sauvegarder()

def menu(utilisateur):
    while True:
        print("\n---------- MENU ----------")
        print("1 - Rechercher un utilisateur")
        print("2 - Lister tous les utilisateurs")
        print("3 - Lister par service")
        print("4 - Changer de mot de passe")
        print("0 - Déconnecter")

        try:
            choix = int(input("Votre choix : "))
        except ValueError:
            print("Erreur : saisir un nombre!")
            continue
    
        if choix == 1:
            rechercher_user()
        elif choix == 2:
            lister_users()
        elif choix == 3:
            lister_par_service()
        elif choix == 4:
            changer_pwd(utilisateur)
        elif choix == 0:    
            print("Déconnexion....")
            break
        else:
            print("Choix non valide!")
        sauvegarder()
