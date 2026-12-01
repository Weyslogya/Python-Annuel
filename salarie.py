class Salarie():
	""" Classe des salariés de l'hôpital """

	def __init__(self, nom, prenom):
		self.nom = nom
		self.prenom = prenom

	### Getters
	def get_nom(self):
		return self.nom

	def get_prenom(self):
		return self.prenom

	### Setters
	def set_nom(self, nv_nom):
		""" Modifie le nom """
		if nv_nom.strip() == "":
			raise ValueError("Le nom de l'employé ne peut pas être vide !")
		self.nom = nv_nom
		
	def set_prenom(self, nv_prenom):
		""" Modifie le prenom """
		if nv_prenom.strip() == "":
			raise ValueError("le nom prénom ne peut pas être vide !")
		self.prenom = nv_prenom	    
