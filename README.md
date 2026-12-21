# **Annuaire des salariés de l'hôpital (Projet T1)**  
*Programme Python en console, rédigé à partir du code fourni (main.py, func.py, user.py, salarie.py, mdp.py, stockage.py, config.py).*  
## **1. Contexte et objectifs**  
Un établissement de santé a besoin d'un **annuaire de ses salariés** qui fonctionne un peu comme un Active Directory simplifié : chaque salarié dispose d'un compte (login + mot de passe), appartient à un service et occupe un poste.  
Le programme doit permettre :  
- de **gérer les comptes** (création, modification, suppression) ;  
- de **sécuriser l'accès** par authentification et mots de passe robustes ;  
- de **consulter l'annuaire** (recherche, listes) ;  
- de **conserver les données** d'une exécution à l'autre.  
Le programme s'utilise uniquement **en console** (menus numérotés).  
## **2. Acteurs**  
  
|  |  |  |  
| - | - | - |  
| **Acteur** |  **Description** |  **Droits** |  
| **Administrateur** |  Utilisateur dont le poste est « Administrateur » |  Toutes les fonctionnalités |  
| **Utilisateur standard** |  Tout autre salarié ayant un compte |  Consultation et changement de son mot de passe |  
| **Système de stockage** |  Base SQLite annuaire.db |  Conserve les comptes entre deux lancements |  
  
## **3. Données gérées**  
Chaque compte contient :  
- **login** : identifiant unique, généré automatiquement ;  
- **nom** et **prénom** ;  
- **service** : choisi dans une liste fermée (Médecine, Infirmerie, Administratif, IT, Direction) ;  
- **poste** : fonction du salarié (texte libre non vide) ;  
- **mot de passe** : jamais stocké en clair, uniquement son empreinte (hash) et son salt ;  
- **nombre d'essais** de connexion échoués et **état verrouillé** ou non ;  
- **première connexion** : indique si le mot de passe temporaire doit encore être changé.  
## **4. Fonctionnalités**  
### **4.1 Démarrage du programme**  
- **F1 : Chargement de l'annuaire.** Au lancement, les comptes sont lus depuis la base et le nombre de comptes chargés est affiché.  
- **F2 : Création du premier administrateur.** Si l'annuaire est vide, le programme demande nom, prénom et un mot de passe fort (saisi deux fois). Le compte est créé dans le service IT avec le poste « Administrateur ».  
### **4.2 Authentification**  
- **F3 : Connexion.** L'utilisateur saisit son login puis son mot de passe.  
  - Login inconnu : message « Utilisateur introuvable ».  
  - Compte verrouillé : accès refusé, il faut contacter l'administrateur.  
  - Mot de passe correct : connexion, compteur d'essais remis à zéro.  
  - Mot de passe incorrect : essai comptabilisé (sur 3) ; au 3e échec, le compte est **verrouillé**.  
- **F4 : Changement obligatoire à la première connexion.** Si le compte est neuf, l'utilisateur doit définir un nouveau mot de passe avant de continuer.  
- **F5 : Déconnexion.** Retour à l'écran de connexion.  
- **F6 : Quitter le programme.** Depuis l'écran de connexion.  
### **4.3 Gestion des comptes (administrateur uniquement)**  
- **F7 : Ajouter un utilisateur.** Saisie du nom, du prénom, du service (liste numérotée) et du poste. Le login et un mot de passe temporaire de 10 caractères aléatoires sont générés. Le mot de passe temporaire est affiché une seule fois pour être communiqué au salarié.  
- **F8 : Modifier un utilisateur.** Après saisie du login, l'administrateur peut modifier le nom, le prénom ou le service.  
- **F9 : Supprimer un utilisateur.** Après saisie du login et confirmation (o/n).  
- **F10 : Réinitialiser un mot de passe.** Génère un nouveau mot de passe temporaire aléatoire et l'affiche.  
- **F11 : Déverrouiller un compte.** Remet l'état à « actif » et le compteur d'essais à zéro.  
### **4.4 Consultation (tous les utilisateurs connectés)**  
- **F12 : Rechercher un utilisateur** par nom ou début de nom.  
- **F13 : Lister tous les utilisateurs**, triés par login, avec leur nombre.  
- **F14 : Lister par service** : pour chaque service, les membres (login, prénom, nom) ou « aucun membre ».  
- **F15 : Changer son mot de passe.** L'utilisateur doit fournir l'ancien mot de passe, puis un nouveau respectant la politique de sécurité.  
### **4.5 Persistance**  
- **F16 : Sauvegarde automatique.** L'annuaire est enregistré dans la base après chaque action de création, modification, suppression et à chaque retour au menu.  
## **5. Matrice des droits**  
  
|  |  |  |  
| - | - | - |  
| **Fonctionnalité** |  **Administrateur** |  **Utilisateur standard** |  
| Se connecter / se déconnecter |  Oui |  Oui |  
| Rechercher, lister, lister par service |  Oui |  Oui |  
| Changer son mot de passe |  Oui |  Oui |  
| Ajouter / modifier / supprimer un utilisateur |  Oui |  Non |  
| Réinitialiser un mot de passe |  Oui |  Non |  
| Déverrouiller un compte |  Oui |  Non |  
  
Le menu affiché dépend du poste : le menu administrateur propose 9 actions, le menu standard en propose 4.  
## **6. Règles de gestion**  
- **RG1 : Login.** Initiale du prénom + point + nom, en minuscules (ex. : Marie DUPONT donne m.dupont). Si le login existe déjà, un numéro est ajouté (m.dupont1, m.dupont2...).  
- **RG2 : Mise en forme.** Le nom est enregistré en MAJUSCULES, le prénom avec une majuscule initiale, le poste avec une majuscule initiale.  
- **RG3 : Champs obligatoires.** Nom, prénom et poste ne peuvent pas être vides.  
- **RG4 : Service.** Il doit appartenir à la liste fixe des services.  
- **RG5 : Politique de mot de passe.** 8 caractères minimum, avec au moins 1 majuscule, 1 minuscule et 1 chiffre.  
- **RG6 : Stockage du mot de passe.** Seule l'empreinte SHA-256 du mot de passe combiné à un salt aléatoire de 8 caractères est conservée.  
- **RG7 : Mot de passe temporaire.** 10 caractères aléatoires (lettres, chiffres, symboles), à changer à la première connexion.  
- **RG8 : Verrouillage.** 3 échecs de connexion consécutifs verrouillent le compte ; seul l'administrateur peut le déverrouiller.  
- **RG9 : Suppression.** Elle nécessite une confirmation explicite.  
- **RG10 : Premier compte.** Le tout premier compte est obligatoirement un administrateur du service IT.  
## **7. Cas d'utilisation**  
### **CU1 : Un administrateur crée un compte**  
1. L'administrateur se connecte et choisit « Ajouter un utilisateur ».  
2. Il saisit le nom, le prénom, choisit le service et saisit le poste.  
3. Le système génère le login et le mot de passe temporaire, enregistre le compte et affiche les identifiants.  
4. L'administrateur transmet les identifiants au salarié.  
### **CU2 : Un salarié se connecte pour la première fois**  
5. Il saisit son login et le mot de passe temporaire.  
6. Le système détecte la première connexion et exige un nouveau mot de passe.  
7. Le salarié saisit l'ancien mot de passe puis un nouveau conforme à la politique.  
8. Le système accède ensuite au menu.  
### **CU3 : Un compte est verrouillé puis débloqué**  
9. Un utilisateur se trompe 3 fois de mot de passe : le compte est verrouillé.  
10. Il contacte l'administrateur.  
11. L'administrateur choisit « Déverrouiller un compte » et saisit le login.  
12. Le système remet le compte à l'état actif ; l'utilisateur peut se reconnecter.  
### **CU4 : Un utilisateur consulte l'annuaire**  
13. Il se connecte et choisit « Rechercher » ou « Lister par service ».  
14. Le système affiche les résultats (ou « Aucun résultat »).  
## **8. Contraintes non fonctionnelles**  
- **Interface :** console uniquement, menus numérotés, messages d'erreur en cas de saisie invalide (texte à la place d'un nombre, choix hors liste).  
- **Sécurité :** aucun mot de passe en clair en base ; limitation des essais de connexion.  
- **Persistance :** base SQLite locale (annuaire.db), table users.  
- **Architecture :** code découpé par responsabilité : main.py (boucle principale), func.py (menus et actions), user.py et salarie.py (classes), mdp.py (sécurité), stockage.py (base), config.py (services et annuaire en mémoire).  
## **9. Écarts constatés entre le code et l'analyse**  
En comparant le code à ce qui est décrit ci-dessus, voici les points à corriger pour que le programme respecte l'analyse :  
- **F4 (première connexion)** : connexion() appelle changer_pwd(user) alors que la fonction changer_pwd() n'accepte aucun paramètre ; cela provoque une erreur. De plus, changer_pwd() redemande un login au lieu d'utiliser l'utilisateur connecté.  
- **F11 (déverrouillage)** : menu_admin appelle deverrouiller_user() alors que la fonction s'appelle deverouiller_user() (une seule lettre « r » de différence).  
- **F10 (réinitialisation)** : après réinitialisation, premiere_connexion n'est pas remis à vrai, donc le mot de passe temporaire n'est pas forcé au changement.  
- **F15 (changement de mot de passe)** : si le login saisi n'existe pas, demander_login() renvoie None et le programme plante.  
- **F8 (modification)** : le poste ne peut pas être modifié depuis le menu, alors que set_poste existe.  
- **F12 à F14 (affichage)** : afficher_user() calcule l'état « VERROUILLE / actif » mais ne l'affiche pas.  
   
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
