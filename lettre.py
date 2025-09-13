import tkinter as tk
import random

# Liste de mots
mots = ["python", "maison", "chat", "soleil", "football"]
mot_secret = random.choice(mots)
lettres_trouvees = []
erreurs = 0
max_erreurs = 6

# Mettre à jour l'affichage du mot
def afficher_mot():
    affichage = ""
    for lettre in mot_secret:
        if lettre in lettres_trouvees:
            affichage += lettre + " "
        else:
            affichage += "_ "
    return affichage

# Vérifier la lettre proposée
def verifier():
    global erreurs
    proposition = entree.get().lower()
    entree.delete(0, tk.END)
    
    if len(proposition) != 1 or not proposition.isalpha():
        resultat.config(text="⚠ Entre UNE lettre.")
        return
    
    if proposition in mot_secret:
        if proposition not in lettres_trouvees:
            lettres_trouvees.append(proposition)
            resultat.config(text="✨ Bien joué !")
        else:
            resultat.config(text="⚠ Lettre déjà utilisée.")
    else:
        erreurs += 1
        resultat.config(text=f"❌ Mauvais choix ({erreurs}/{max_erreurs})")
    
    mot_label.config(text=afficher_mot())
    
    # Vérifier victoire
    if all(l in lettres_trouvees for l in mot_secret):
        resultat.config(text=f"✅ Bravo ! Le mot était {mot_secret}")
        bouton.config(state="disabled")
    
    # Vérifier défaite
    if erreurs >= max_erreurs:
        resultat.config(text=f"💀 Game Over ! Le mot était {mot_secret}")
        bouton.config(state="disabled")

# Fenêtre
fenetre = tk.Tk()
fenetre.title("🔤 Jeu du Mot Secret")
fenetre.geometry("450x300")

titre = tk.Label(fenetre, text="Devine le mot secret !", font=("Arial", 14))
titre.pack(pady=10)

mot_label = tk.Label(fenetre, text=afficher_mot(), font=("Arial", 18))
mot_label.pack(pady=10)

entree = tk.Entry(fenetre, font=("Arial", 14))
entree.pack(pady=5)

bouton = tk.Button(fenetre, text="Proposer", command=verifier, font=("Arial", 12))
bouton.pack(pady=5)

resultat = tk.Label(fenetre, text="", font=("Arial", 12))
resultat.pack(pady=10)

fenetre.mainloop()
