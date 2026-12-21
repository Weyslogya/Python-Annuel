from stockage import sauvegarder
from  config import annuaire, SERVICES, SITES
from user import User
from mdp import  generer_pwd, generer_salt, hasher_pwd, pwd_valide, saisir_pwd

ROLES_CREABLES_ADMIN = ["salarie"]
ROLES_CREABLES_SUPER = ["admin", "salarie"]


### ------------ Outils de saisie ------------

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
            
def choisir_dans_liste(titre, liste):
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
    if user is not None and not peut_gerer(admin, user):
        print("Vous n'avez pas les droits sur ce compte.")
        return None
    return user

### ------------ Gestion des utilisateurs ------------

def choisir_role(admin, site):
    if not admin.est_superadmin():
        return chosir_dans_liste("Choisir le rôle :", ROLES_CREABLES_ADMIN)
    while True:
        role = choisir_dans_liste("Choisir le rôle :", ROLES_CREABLES_SUPER)
        if role == "admin" and admin_du_site(site) is not None:
            print("Le site ", site ," a déjà un administrateur :", admin_du_site(site).get_login())
        else:
            return role

def ajouter_user(admin):
    nom = saisir_non_vide("Nom : ").upper()
    prenom = saisir_non_vide("Prenom : ").capitalize()
    service = choisir_dans_liste("Choisir le service :", SERVICES)
    if admin.est_superadmin():
        site = choisir_dans_liste("Choisir le site :", SITES)
    else:
        site = admin.get_site()
    role = choisir_role(admin, site)

    login = generer_login(nom, prenom)
    pwd = generer_pwd(10)
    salt = generer_salt()
    annuaire[login] = User(login, nom, prenom, service, site, role, hasher_pwd(pwd, salt), salt, True)
    sauvegarder()
    print("===> Utilisateur créé !")
    print("    Login : ", login)
    print("    Mot de passe temporaire ===>", pwd, "<=== (à communiquer, il n'est pas stocké en clair)")
    
def modifier_user(admin):
    user = demander_login_gerable(admin)
    if user is not None:
        print("1 - Modifier le nom")
        print("2 - Modifier le prénom")
        print("3 - Modifier le service")
        if admin.est_superadmin():
            print("4 - Modifier le site")
            print("5 - Modifier le rôle")
        choix = input("Votre choix : ")
        try:
            if choix == "1":
                user.set_nom(input("Nouveau nom : ").strip().upper())
            elif choix == "2":
                user.set_prenom(input("Nouveau prenom : ").strip().capitalize())
            elif choix == "3":
                user.set_service(choisir_dans_liste("Choisir le service :", SERVICES))
            elif choix == "4" and admin.est_superadmin() and not user.est_superadmin():
                site = choisir_dans_liste("Choisir le site :", SITES)
                if user.est_admin() and admin_du_site(site) is not None:
                    print("Ce site a déjà un administrateur.")
                else:
                    user.set_site(site)
            elif choix == "5" and admin.est_superadmin() and not user.est_superadmin():
                role = choisir_dans_liste("Choisir le rôle :", ROLES_CREABLES_SUPER)
                if role == "admin" and admin_du_site(user.get_site()) is not None:
                    print("Ce site a déjà un administrateur.")
                else:
                    user.set_role(role)
            else:
                print("Choix non valide !")
                return
            print("Modification enregistrée.")
        except ValueError as e:
            print(e)
        sauvegarder()
            
def supprimer_user(admin):
    user = demander_login_gerable(admin)
    if user is None:
        return
    if user.est_superadmin() or user is admin:
        print("Ce compte ne peut pas être supprimmé.")
        return
    confirm = input("Supprimer " + user.get_login() + " ? (o/n) : ")
    if confirm.lower() == "o":
        del annuaire[user.get_login()]
        print("Utilisateur supprimé.")
    else:
        print("Suppression annulée.")
    sauvegarder()
        
def rechercher_user(admin):
    mot = input("Nom (ou début du nom) à rechercher : ").strip().upper()
    trouve = False
    for login in sorted(annuaire):
        u = annuaire[login]
        if peut_voir(admin, u) and u.get_nom().startswith(mot):
            u.afficher_user()
            trouve = True
    if not trouve:
        print("Aucun résultat.")
        
def lister_users(admin):
    nombre = 0
    for site in SITES:
        visibles = [annuaire[l] for l in sorted(annuaire) if annuaire[l].get_site() == site and peut_voir(admin, annuaire[l])]
        if len(visibles) > 0:
            print("\n== Site de", site, "==")
            for u in visibles:
                u.afficher_user()
            nombre += len(visibles)
    print("\nNombre d'utilisateurs :", nombre)

def lister_par_service(admin):
    """ Affiche les membres de chaque groupe """
    for service in SERVICES:
        print("\n== Service", service, "==")
        vide = True
        for login in sorted(annuaire):
            u = annuaire[login]
            if u.get_service() == service and peut_voir(admin, u):
                etat = "VERROUILLE" if u.get_verrouille() else "actif"
                print(" -", login, "(", u.get_prenom(), u.get_nom(), "-", u.get_site(), "-", etat, ")")
                vide = False
        if vide:
            print("(aucun membre)")

### ------------ Mots de passe et connexion ------------
            
def connexion():
    """ Ouverture de session : 3 essais maximum, puis le compte est verrouillé """
    login = input("\nLogin : ").strip().lower()
    if login == "quitter":
        return "quitter"
    pwd = saisir_pwd("Mot de passe : ")

    user = annuaire.get(login)
    if user is None:
        print("login ou mot de passe incorrect.")
        return None 
    if user.get_verrouille():
        print("Comppte verrouillé ! Contactez un administrateur.")
        return None

    if not user.verifier_pwd(pwd):
        if user.connexion_echouee():
            print("Trop d'échecs : le compte", user.get_login(), "est VERROUILLE.")
        else:
            print("Login ou mot de passe incorrect. Essai", user.get_essais(), "/3")
        return None

    user.connexion_reussie()
    if not user.est_admin():
        print("Accès refusé : cet espace est réservé aux administrateurs.")
        return None

    print("===> Connexion réussie,, bienvenue", user.get_prenom(), user.get_nom(), "(" + user.get_site() + ") !")
    if user.get_premiere_connexion():
        print("Première connexion : vous devez changer votre mot de passe.")
        if not changer_pwd(user):
            print("Mot de passe non changé, connnexion refusée.")
            return None
    return user

def changer_pwd(user):
    """ Changement de mot de passe par l'utilisateur (il doit connaître l'ancien) """
    ancien = saisir_pwd("Ancien mot de passe : ")
    if not user.verifier_pwd(ancien):
        print("Ancien mot de passe incorrect.")
        return False
    nouveau = saisir_pwd("Nouveau mot de passe (8 car. min, 1 majuscule, 1 minuscule, 1 chiffre) : ")
    if not pwd_valide(nouveau):
        print("Mot de passe trop faible, il n'a pas été modifié.")
        return False
    if nouveau != saisir_pwd("Confirmer le nouveau mot de passe : "):
        print("Le smots de passe ne correspondent pas.")
        return False
    user.set_pwd(nouveau)
    print("Mot de passe modifié.")
    return True
            
def reinitialiser_pwd(admin):
    """ Action de l'administrateur : nouveau mot de passe aléatoire """
    user = demander_login_gerable(admin)
    if user is not None:
        pwd = generer_pwd(10)
        user.set_pwd(pwd, temporaire = True)
        user.deverouiller()
        print("Nouveau mot de passe temporaire :", pwd)
        sauvegarder()
        
def deverrouiller_user(admin):
    login = input("Login utilisateur  : ").strip().lower()
    user = annuaire.get(login)
    if user is None:
        print("Utilisateur intouvable !")
        return 
    if not peut_gerer(admin, user) and not user.est_superadmin():
        print("Vous n'avez pas les droits sur ce compte.")
        return
    if user.get_verrouille():
        user.deverouiller()
        print("Le compte est déverouillé.")
        sauvegarder()
    else:
        print("Ce comppte n'est pas verrouillé.")

## ------------ Menu ------------

def menu_admin(utilisateur):
    while True:
        titre = "SUPER ADMIN" if utilisateur.est_superadmin() else "ADMIN " + utilisateur.get_site()
        print("\n---------- MENU", titre ,"----------")
        print("1 - Ajouter un utilisateur")
        print("2 - Modifier un utilisateur")
        print("3 - Supprimer un utilisateur")
        print("4 - Rechercher un utilisateur")
        print("5 - Lister les utilisateurs")
        print("6 - Lister par service")
        print("7 - Changer mon mot de passe")
        print("8 - Réinitialiser un mot de passe")
        print("9 - Déverouiller un compte")
        print("0 - Se déconnecter")

        try:
            choix = int(input("Votre choix : "))
        except ValueError:
            print("Erreur : saisir un nombre !")
            continue
        
        if choix == 1:
            ajouter_user(utilisateur)
        elif choix == 2:
            modifier_user(utilisateur)
        elif choix == 3:
            supprimer_user(utilisateur)
        elif choix == 4:
            rechercher_user(utilisateur)
        elif choix == 5:
            lister_users(utilisateur)
        elif choix == 6:
            lister_par_service(utilisateur)
        elif choix == 7:
            changer_pwd(utilisateur)
        elif choix == 8:
            reinitialiser_pwd(utilisateur)
        elif choix == 9:
            deverrouiller_user(utilisateur)
        elif choix == 0:
            print("Déconnexion....")
            break
        else:
            print("Choix non valide !")
        sauvegarder()
    