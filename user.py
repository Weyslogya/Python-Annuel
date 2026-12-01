from salarie import Salarie
from config import SERVICES
from mdp import generer_salt, hasher_pwd

class User(Salarie):
    """ Classe des utilisateurs """
    
    def __init__(self, nom, prenom, login, service, pwd_hash, salt):
        Salarie.__init__(self, nom, prenom)
        self.login = login
        self.service = service
        self.pwd_hash = pwd_hash
        self.salt = salt
        self.essais = 0
        self.verrouille = False
        
        
    ### Getters
    def get_login(self):
        return self.login
    
    def get_service(self):
        return self.service
        
    ### Setters
    def set_service(self, nv_service):
        if nv_service not in SERVICES:
            print("Le service n'existe pas.")
        else:
            self.service = nv_service
            print("Le service a été modifié.")
            
    def set_pwd(self, nv_pwd):
        ### Génération d'un nouveau mot de passe
        self.salt = generer_salt()
        self.pwd_hash = hasher_pwd(nv_pwd, self.salt)
        
    def afficher_user(self):
        etat = "VERROUILLE" if self.verrouille else "actif"
        print("Login :", self.login, "| Nom :", self.nom, "| Prenom :", self.prenom, "| Sevice :", self.service,)
        
