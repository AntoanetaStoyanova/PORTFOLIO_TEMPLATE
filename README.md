# Portfolio — Sophie Dupont

Site portfolio personnel, développé avec **Flask** (Python).

---

## 🗂 Structure du projet

```
portfolio/
├── app.py                  ← serveur Flask (routes)
├── requirements.txt        ← dépendances Python
├── Procfile                ← pour le déploiement Render
├── templates/
│   ├── base.html           ← template commun (nav + footer)
│   ├── index.html          ← page À propos / Accueil
│   ├── portfolio.html      ← page Portfolio
│   └── contact.html        ← page Contact
└── static/
    ├── css/style.css       ← tout le style
    ├── js/main.js          ← animations, menu burger
    └── img/                ← tes photos, CV PDF, captures de projets
```

---

## ✏️ Personnaliser le site

### 1. Tes informations personnelles
Ouvre chaque fichier HTML dans `templates/` et cherche les commentaires `<!-- ✏️ -->` — ils indiquent les endroits à modifier :
- **Nom, bio, ville** → `index.html`
- **Projets** → `portfolio.html`
- **E-mail, LinkedIn, Behance** → `contact.html` + `base.html`

### 2. Ta photo
Mets ton fichier image dans `static/img/photo.jpg` puis décommente cette ligne dans `index.html` :
```html
<!-- <img src="{{ url_for('static', filename='img/photo.jpg') }}" alt="Sophie Dupont" /> -->
```
Et supprime (ou commente) la ligne `<div class="portrait-placeholder">`.

### 3. Tes projets
Dans `portfolio.html`, duplique un bloc `<article class="project-card">` pour chaque nouveau projet.
Ajoute tes captures d'écran dans `static/img/` et remplace le placeholder.

### 4. Ton CV
Place ton CV en PDF dans `static/img/cv-sophie-dupont.pdf`.

---

## 🚀 Lancer le site en local

```bash
# 1. Créer un environnement virtuel (une seule fois)
python -m venv venv

# 2. L'activer
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Lancer le serveur
python app.py
```
Ouvre ensuite **http://127.0.0.1:5000** dans ton navigateur.

---

## 🌐 Mettre en ligne gratuitement avec Render

GitHub Pages ne supporte pas Python/Flask nativement.
On utilise **Render.com** qui est 100 % gratuit et donne une vraie URL publique.

### Étape 1 — Mettre le code sur GitHub
1. Crée un compte sur [github.com](https://github.com) si tu n'en as pas.
2. Crée un nouveau dépôt (repository) public, ex : `portfolio`.
3. Upload tous les fichiers du projet dans ce dépôt
   (ou utilise `git push` si tu es à l'aise avec Git).

### Étape 2 — Déployer sur Render
1. Crée un compte gratuit sur [render.com](https://render.com).
2. Clique **New → Web Service**.
3. Connecte ton dépôt GitHub.
4. Configure :
   - **Build Command** : `pip install -r requirements.txt`
   - **Start Command** : `gunicorn app:app`
   - **Environment** : Python 3
5. Clique **Deploy** — dans 2 minutes, tu as une URL du style :
   `https://portfolio-sophie-dupont.onrender.com` 🎉

### Étape 3 — Partager l'URL
Envoie simplement l'URL aux recruteurs. Le site est accessible 24/7.

---

## 📧 Activer l'envoi d'e-mails (formulaire contact)

Pour l'instant le formulaire affiche un message de confirmation sans vraiment envoyer d'e-mail.
Pour activer l'envoi réel, la solution la plus simple est d'utiliser **EmailJS** (sans serveur) :
- Crée un compte sur [emailjs.com](https://emailjs.com) (gratuit jusqu'à 200 mails/mois)
- Remplace le formulaire Flask par un formulaire HTML qui appelle l'API EmailJS en JavaScript

---

## 🎨 Modifier les couleurs

Tout est dans `static/css/style.css`, section `:root` :
```css
:root {
  --cream:  #F7F3EE;   /* fond principal */
  --ink:    #1A1714;   /* texte foncé */
  --terra:  #C4714A;   /* couleur accent (terracotta) */
  --muted:  #8C7B6E;   /* texte secondaire */
}
```
Change `--terra` pour personnaliser la couleur d'accent selon ta charte.
