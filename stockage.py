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
      login      TEXT PRIMARY KEY,
      nom        TEXT NOT NULL,
      prenom     TEXT NOT NULL,
      service    TEXT NOT NULL,
      pwd_hash   TEXT NOT NULL,
      salt       TEXT NOT NULL,
      poste      TEXT NOT NULL,
      essais     INTEGER NOT NULL DEFAULT 0,
      verrouille INTEGER NOT NULL DEFAULT 0  
    )""")
  return con

def charger():
    """ Remplit l'annuaire depuis la base """
    con = ouvrir()
    try:
      lignes = con.execute(
        "SELECT nom, prenom, login, service, pwd_hash, salt, poste, essais, verrouille FROM users"
      ).fetchall()
    finally:
      con.close()
    for nom, prenom, login, service, pwd_hash, salt, poste, essais, verrouille, in lignes:
      u = User(nom, prenom, login, service, pwd_hash, salt, poste)
      u.essais = essais
      u.verrouille = bool(verrouille)
      annuaire[login] = u
    print(len(annuaire), "utilisateur(s) chargé(s).")
  
def sauvegarder():
  """ Réécrit l'annuaire dans la base (en une seule transaction) """
  donnees = [(u.nom, u.prenom, u.login, u.service, u.pwd_hash, u.salt,  u.poste, u.essais, int(u.verrouille)) for u in annuaire.values()]
  con = ouvrir()
  try:
    with con:
      con.execute("DELETE FROM users")
      con.executemany("INSERT INTO users VALUES (?,?,?,?,?,?,?,?,?)", donnees)
  finally:
    con.close()
