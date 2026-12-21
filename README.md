Projet Annuel – Espace d'administration de l'annuaire

Programme Python en ligne de commande pour gérer l'annuaire des utilisateurs d'un établissement réparti sur 4 sites. L'espace est réservé aux administrateurs : un salarié ne peut pas s'y connecter.
Lancement

python3 main.py

    Tapez quitter comme login pour fermer le programme.
    Lancez-le dans un vrai terminal : la saisie du mot de passe est masquée (getpass).

Sites et rôles
Site	Administrateur
Paris	Super administrateur (siège)
Marseille	Un administrateur de site
Lyon	Un administrateur de site
Toulouse	Un administrateur de site
Rôle	Peut se connecter	Droits
superadmin	Oui	Voit et gère tous les sites. Seul à pouvoir créer un admin, changer le site ou le rôle d'un utilisateur.
admin	Oui	Voit et gère uniquement les salariés de son site. Ne peut pas toucher aux autres admins ni au super admin.
salarie	Non	Présent dans l'annuaire, sans accès à l'espace d'administration.

Règles :

    Un seul administrateur par site.
    Le super administrateur ne peut pas être supprimé.
    Un administrateur de site peut déverrouiller le super administrateur, pour ne jamais bloquer tout le système.

Super administrateur

Le compte superadmin (site de Paris) existe dès l'installation : il n'est pas créé au démarrage du programme. Au chargement, si aucun super admin n'est présent dans la base, il est installé automatiquement depuis config.py.

    Login : superadmin
    Le mot de passe initial est communiqué séparément. Seule son empreinte (hash + salt) figure dans config.py.
    Le changement de mot de passe est obligatoire à la première connexion.

Fonctionnalités (menu administrateur)

    Ajouter un utilisateur (login et mot de passe temporaire générés automatiquement)
    Modifier un utilisateur (nom, prénom, service ; site et rôle pour le super admin)
    Supprimer un utilisateur
    Rechercher un utilisateur par nom
    Lister les utilisateurs, regroupés par site
    Lister par service
    Changer son mot de passe
    Réinitialiser le mot de passe d'un utilisateur
    Déverrouiller un compte

L'affichage des utilisateurs indique toujours le statut de verrouillage (actif ou VERROUILLE).
Données utilisateur

    Login (1re lettre du prénom + "." + nom, avec un numéro en cas de doublon)
    Nom, prénom
    Service : Médecine, Infirmerie, Administratif, IT, Direction
    Site
    Rôle
    Empreinte du mot de passe (hash SHA-256) et salt
    Première connexion (changement de mot de passe obligatoire)
    Nombre d'essais ratés et statut de verrouillage

Sécurité

    Mots de passe jamais stockés en clair : seule l'empreinte SHA-256 du mot de passe + salt est enregistrée.
    Saisie masquée des mots de passe à l'écran (getpass).
    Politique de mot de passe : 8 caractères minimum, 1 majuscule, 1 minuscule, 1 chiffre.
    Verrouillage du compte après 3 mots de passe incorrects.
    Mot de passe temporaire à la création et à la réinitialisation, avec changement imposé à la connexion suivante.

Organisation des fichiers
Fichier	Rôle
main.py	Point d'entrée : chargement, connexion, menu
config.py	Services, sites, rôles, compte super admin, annuaire en mémoire
salarie.py	Classe Salarie (nom, prénom)
user.py	Classe User (hérite de Salarie) : rôle, site, mot de passe, verrouillage
func.py	Fonctions du menu, connexion et gestion des droits par site
mdp.py	Génération, hachage, saisie masquée et validation des mots de passe
stockage.py	Lecture et écriture de la base SQLite, installation du super admin
annuaire.db	Base de données SQLite (créée automatiquement)
