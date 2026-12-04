from pathlib import Path
import sqlite3
from config import annuaire
from user import User

FICHIER = Path(__file__).resolve().parent / "annuaire.db"

def ouvrir():
  """ Ouvre la base et crée la table si elle n''existe pas """
  con =  sqlite3.connect(FICHIER)
  con.execute(""" 
    CREATE TABLE IF NOT EXISTS users (
      login                 TEXT PRIMARY KEY,
      nom                   TEXT NOT NULL,
      prenom                TEXT NOT NULL,
      service               TEXT NOT NULL,
      pwd_hash              TEXT NOT NULL,
      salt                  TEXT NOT NULL,
      poste                 TEXT NOT NULL,
      essais                INTEGER NOT NULL DEFAULT 0,
      verrouille            INTEGER NOT NULL DEFAULT 0,
      premiere_connexion    INTEGER NOT NULL DEFAULT 1 
    )""")
  return con

def charger():
    """ Remplit l'annuaire depuis la base """
    con = ouvrir()
    try:
      lignes = con.execute(
        "SELECT login, nom, prenom, service, pwd_hash, salt, poste, essais, verrouille, premiere_connexion FROM users"
      ).fetchall()
    finally:
      con.close()
    for login, nom, prenom, service, pwd_hash, salt, poste, essais, verrouille, premiere_connexion in lignes:
      u = User( login, nom, prenom, service, pwd_hash, salt, poste, premiere_connexion)
      u.essais = essais
      u.verrouille = bool(verrouille)
      u.premiere_connexion = bool(premiere_connexion)
      annuaire[login] = u
    print(len(annuaire), "utilisateur(s) chargé(s).")
  
def sauvegarder():
  """ Réécrit l'annuaire dans la base (en une seule transaction) """
  donnees = [(u.login, u.nom, u.prenom, u.service, u.pwd_hash, u.salt,  u.poste, u.essais, int(u.verrouille), u.premiere_connexion) for u in annuaire.values()]
  con = ouvrir()
  try:
    with con:
      con.execute("DELETE FROM users")
      con.executemany("INSERT INTO users VALUES (?,?,?,?,?,?,?,?,?,?)", donnees)
  finally:
    con.close()
