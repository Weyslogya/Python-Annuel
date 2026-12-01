import string
import hashlib
import random

def generer_pwd(taille):
    """ 
    Génère un mot de passe alééatoire de la taille demandée
    
    Paramètres :
    ------------
    taille : int
        Nombre de caractère souhaité
        
    Retour :
    --------
    pwd : str
        Mot de passe généré 
    """
    liste_car = string.ascii_letters + string.digits + string.punctuation
    pwd = ""
    for i in range(taille):
        pwd += liste_car[random.randint(0, len(liste_car) -1)] 
    return pwd

def generer_salt():
        """
        Génère un salt aléatoire de 8 caractères
        
        Retour :
        --------
        salt : str
            Salt aléatoire 
        """
        salt = ""
        for i in range(8):
            salt += random.choice(string.ascii_letters + string.digits)
        return salt

def hasher_pwd(pwd, salt):
        """
        Retourne l'empreinte sha256 de mot de passe + salt
        
        Paramètres :
        ------------
        pwd : str
            Mot de passe 
        
        salt : str
            self
            
        Retoutrne :
        -----------
        str hexadecimal
            Empreinte du mot de passe combiné au salt
        
        """
        pwd_bytes = (pwd + salt).encode()
        return hashlib.sha256(pwd_bytes).hexdigest()
        
def verif_pwd(user, pwd):
    """
    Vérifie un mot de passe : on hashe ce qui est saisi et on compare aux empreintes 
    
    Paramètres :
    ------------
    user : str
        Utilisateur de l'annuaire
    pwd : str
        Mot de passe utilisateur 
        
    Retourne :
    ---------- 
    bool
        Vrai si la fonction renvoie la même valeur que le hash du mot de passe utilisateur
        Faux si la fonction renvoie un valeur différente au hash du mot de passe utilisateur
    """
    return hasher_pwd(pwd, user.salt) == user.pwd_hash
    
def pwd_valide(pwd):
    """ 
    Politique de mot de passe : 8 caractères min, 1 majuscule, 1 minuscule, 1 chiffre 
    
    Paramètres :
    ------------
    pwd : str
        Mot de passe 
        
    Retourne :
    ---------- 
    bool
        Vrai si toutes les politiques renvoie Vrai
        Faux si l'une des politiques n'est pas respecter
    """
    maj = False
    minus = False
    chiffre = False
    for c in pwd:
        if c in string.ascii_uppercase:
            maj = True
        if c in string.ascii_lowercase:
            minus = True
        if c in string.digits:
            chiffre = True
            
    return len(pwd) >= 8 and maj and minus and chiffre
