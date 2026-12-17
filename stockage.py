from pathlib import Path
import sqlite3
from config import annuaire, SUPER_ADMIN, SITE_SIEGE
from user import User

FICHIER = Path(__file__).resolve().parent / "annuaire.db"

COLONNES = "login, nom, prenom, service, site, role, pwd_hash, salt, premiere_connexion, essais, verrouille"

def creer_table(con):
  con.execute(""" 
    CREATE TABLE IF NOT EXISTS users (
      login                 TEXT PRIMARY KEY,
      nom                   TEXT NOT NULL,
      prenom                TEXT NOT NULL,
      service               TEXT NOT NULL,
      site                  TEXT NOT NULL,
      role                  TEXT NOT NULL,
      pwd_hash              TEXT NOT NULL,
      salt                  TEXT NOT NULL,
      premiere_connexion    INTEGER NOT NULL DEFAULT 1,
      essais                INTEGER NOT NULL DEFAULT 0,
      verrouille            INTEGER NOT NULL DEFAULT 0
    )""")

def migrer_ancienne_base(con):
  colonnes = [ligne[1] for ligne in con.execute("PRAGMA table_info(users)")]
  if "poste" in colonnes:
    print("Mise à jour de l'ancienne base...")
    con.execute("ALTER TABLE users RENAME TO  users_ancien")
    creer_table(con)
    con.execute("INSERT INTO users (" + COLONNES + ")"
                                    "SELELCT login, nom, prenom, service, ?, 'salarie', pwd_hash, salt, premiere_connexion, essais, verrouille "
                                    "FROM users_ancien", (SITE_SIEGE,))
    con.execute("DROP TABLE users_ancien")
    con.commit()

def ouvrir():
  con = sqlite3.connect(FICHIER)
  creer_table(con)
  migrer_ancienne_base(con)
  return con

def installer_superadmin():
  for u in annunaire.values():
    if u.est_superadmin():
      return
  s = SUPER_ADMIN
  admin = User(s["login"], s["nom"], s["prenom"], s["service"], s["site"], s["role"], s["pwd_hash"], s["salt"], True)
  annuaire[admin.get_login()] = admin

def charger():
  con = ouvrir()
  try:
    lignes = con.execute("SELECT " + COLONNES + " FROM users").fetchall()
  finally:
    con.close()
  for login, nom, prenomm, service, site, role, pwd_hash, salt, premiere_connexion, essais, verrouille in lignes:
    annuaire[login] = User(login, nom, prenom, service, site, role, pwd_hash, salt, bool(premiere_connexion), essais, bool(verrouille))
    installer_superadmin()
    sauvegarder()
    print(len(annuaire), "utilisateur(s) chargé(s)")

def sauvegarder():
  donnees = [u.vers_tuple() for u in annuaire.values()]
  con = ouvrir()
  try:
    with con:
      con.execute("DELETE FROM users")
      con.executemany("INSERT INTO users (" + COLONNES + ") VALUES (?,?,?,?,?,?,?,?,?,?,?)", donnees)
  finally:
    con.close()
