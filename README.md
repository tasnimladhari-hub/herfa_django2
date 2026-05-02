# HERFA — Gestion Artisanale 🪬

Projet Django — Advanced Python Programming 2025-2026  
Enseignant : N. OUERHANI

## Lancer le projet

```bash
# 1. Créer l'environnement virtuel
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Appliquer les migrations
python manage.py migrate

# 4. Créer un superutilisateur
python manage.py createsuperuser

# 5. Lancer le serveur
python manage.py runserver
```

Accéder à : http://127.0.0.1:8000  
Admin Django : http://127.0.0.1:8000/admin

Identifiants par défaut : **admin / admin123**

---

## Structure du projet

```
herfa_project/
├── produits/        — CRUD produits artisanaux + upload image
├── stock/           — Gestion des mouvements de stock
├── clients/         — CRUD clients
├── ventes/          — CRUD ventes avec lignes de vente
├── accounts/        — Authentification login/logout
├── templates/       — Templates Django (Bootstrap 5)
├── static/          — CSS personnalisé HERFA
└── media/           — Images uploadées
```

## Répartition Binômes

| Binôme 1 | Binôme 2 |
|---|---|
| App `produits` (CRUD + image) | App `clients` (CRUD) |
| App `stock` (mouvements) | App `ventes` (CRUD + lignes) |
| Setup projet + base.html | Auth login/logout + dashboard |
| Pagination + recherche produits | Recherche clients + UI responsive |

## Bonus obtenus (toutes les options)

- ✅ Homepage aesthetic (+1)
- ✅ Authentification login/logout (+2)
- ✅ Multiple tables avec relations (+2)
- ✅ Recherche dans la base (+1)
- ✅ Bootstrap 5 (+1)
- ✅ Pagination (+1)
- ✅ Upload image (+2)
- ✅ Interface responsive (+1)

**Total : 15/15 + 11 pts bonus**
