from salarie import Salarie
from config import SERVICES, SITES, ROLES
from mdp import generer_salt, hasher_pwd

ESSAIS_MAX = 3

class User(Salarie):
    """ Classe des utilisateurs """
    
    def __init__(self, login, nom, prenom, service, site, role, pwd_hash, salt, premiere_connexion = True, essais = 0, verrouille = False):
        Salarie.__init__(self, nom, prenom)
        self.login = login
        self.service = service
        self.site = site
        self.role = role
        self.pwd_hash = pwd_hash
        self.salt = salt
        self.premiere_connexion = premiere_connexion
        self.essais = essais
        self.verrouille = verrouille
        
        
    ### Getters
    def get_login(self):
        return self.login
    
    def get_service(self):
        return self.service
        
    def get_role(self):
        return self.role
    
    def get_site(self):
        return self.site

    def get_essais(self):
        return self.essais

    def get_verrouille(self):
        return self.verrouille

    def get_premiere_connexion(self):
        return self.premiere_connexion
        
    ### Setters
    def set_service(self, nv_service):
        if nv_service not in SERVICES:
            print("Le service n'existe pas.")
        else:
            self.service = nv_service
            print("Le service a été modifié.")

    def set_site(self, nv_site):
        if nv_site not in SITES:
            raise ValueError("Le site n'existe pas !")
        self.site = nv_site

    def set_role(self, nv_role):
        if nv_role not in ROLES:
            raise ValueError("Le rôle n'existe pas !")
        self.role = nv_role

    ### Methode role
    def est_superadmin(self):
        return self.role == "superadmin"
    
    def est_admin(self):
        return self.role in ("admin", "superadmin")

    ### Méthode mot de passe
    def verifier_pwd(self, pwd):
        return hasher_pwd(pwd, self.salt) == self.pwd_hash

    def set_pwd(self, nv_pwd, temporaire = False):
        ### Génération d'un nouveau mot de passe
        self.salt = generer_salt()
        self.pwd_hash = hasher_pwd(nv_pwd, self.salt)
        self.premiere_connexion = temporaire

    ### Verrouillage
    def connexion_reussie(self):
        self.essais = 0

    def connexion_echouee(self):
        self.essais += 1
        if self.essais >= ESSAIS_MAX:
            self.verrouille = True
            return True
        return False

    def deverouiller(self):
        self.verrouille = False
        self.essais = 0

    ### Méthodes sauvegarde & affichage
    def vers_tuple(self):
        return (self.login, self.nom, self.prenom, self.service, self.site, self.role, self.pwd_hash, self.salt, int(self.premiere_connexion), self.essais, int(self.verrouille))

    def afficher_user(self):
        etat = "VERROUILLE" if self.verrouille else "actif"
        print("Login:", self.login ,"| Nom :", self.nom, "| Prenom :", self.prenom, "| Site :", self.site, "| Service :", self.service, "| Role :", self.role, "| Statut :", etat)
        
