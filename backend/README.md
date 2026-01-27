# Quoday Backend API v2.0

Backend API pour **Quoday** - Une plateforme sociale de partage et découverte de citations inspirantes.

**Version 2.0** - Nouveau schéma de base de données

Construit avec **FastAPI**, **GraphQL (Strawberry)**, et **PostgreSQL (NeonDB)**.

---

## 🚀 Fonctionnalités

- **API GraphQL** complète avec Strawberry GraphQL
- **Authentification JWT** sécurisée
- **Base de données PostgreSQL** avec NeonDB serverless
- **Gestion des Utilisateurs** - Inscription, connexion, profils
- **Citations** - Utilisateurs ET personnalités célèbres
- **Citation du Jour** - Système de daily quote
- **Commentaires** - Interaction sociale
- **Abonnements** - Free et Premium (prêt pour l'implémentation)
- **Reformulation IA** - Mock prêt pour intégration AI réelle

---

## 📋 Prérequis

- Python 3.10 ou supérieur
- Base de données NeonDB PostgreSQL
- pip ou Poetry pour la gestion des packages

---

## 🛠️ Installation

### 1. Cloner le repository

```bash
cd backend
```

### 2. Créer un environnement virtuel

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configurer les variables d'environnement

Le fichier `.env` est déjà configuré avec la connexion NeonDB :

```env
DATABASE_URL=postgresql://neondb_owner:npg_LfNBV2lqOxc3@ep-divine-lab-agj3f9au-pooler.c-2.eu-central-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
JWT_SECRET=06PNYslhhSMaFaDqwlY1awPslrZXFRvYordwfTFeOqI
DEBUG=True
```

### 5. Migrer la base de données

```bash
# Supprimer les anciennes tables et créer le nouveau schéma
python scripts/migrate_db.py
```

### 6. (Optionnel) Peupler avec des données de test

```bash
python scripts/seed_db.py
```

---

## 🏃 Lancer l'Application

### Mode développement (avec auto-reload)

```bash
python run.py
```

Ou:

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

L'API sera disponible sur :
- **API**: http://localhost:8000
- **GraphQL Playground**: http://localhost:8000/graphql
- **API Docs**: http://localhost:8000/docs

---

## 📚 Schéma de Base de Données

### Tables

#### **users**
- `id` (UUID, PK)
- `pseudo` (unique)
- `email` (unique)
- `password_hash`
- `avatar_url` (nullable)
- `created_at`

#### **citations**
- `id` (UUID, PK)
- `msg` (text)
- `created_at`
- `user_id` (FK users, **nullable**)
- `author_name` (nullable)
- `author_avatar_url` (nullable)
- `is_daily` (boolean)

**Règle métier:**
- Si `user_id IS NULL` → citation réelle (personnalité connue)
- Si `user_id IS NOT NULL` → citation créée par un utilisateur

#### **comments**
- `id` (UUID, PK)
- `user_id` (FK users)
- `citation_id` (FK citations)
- `content`
- `created_at`

#### **subscriptions**
- `id` (UUID, PK)
- `user_id` (FK users)
- `plan` (free/premium)
- `started_at`
- `ends_at` (nullable)

#### **ai_reformulations**
- `id` (UUID, PK)
- `user_id` (FK users)
- `input_text`
- `output_text`
- `tone`
- `created_at`

---

## 🎯 API GraphQL

### Queries (5)

```graphql
# Récupérer la citation du jour
dailyQuote

# Récupérer le feed de citations (paginé)
quotesFeed(limit: Int, offset: Int)

# Récupérer un utilisateur par ID
user(userId: UUID)

# Récupérer les commentaires d'une citation
comments(citationId: UUID)

# Récupérer l'utilisateur connecté
me
```

### Mutations (6)

```graphql
# Inscription
register(input: RegisterInput)

# Connexion
login(input: LoginInput)

# Créer une citation (utilisateur OU réelle)
createCitation(input: CreateCitationInput)

# Commenter une citation
commentCitation(input: CreateCommentInput)

# Définir une citation du jour
setDailyCitation(citationId: UUID)

# Reformuler avec IA (mock)
reformulateCitation(input: ReformulateInput)
```

---

## 📖 Guide de Test Complet

Consultez [POSTMAN_GUIDE.md](POSTMAN_GUIDE.md) pour :
- Toutes les requêtes GraphQL
- Exemples de body JSON
- Gestion de l'authentification
- Scénarios de test complets

---

## 🔐 Authentification

Pour les endpoints protégés, incluez le token JWT dans le header `Authorization`:

```
Authorization: Bearer your-jwt-token-here
```

### Exemple avec curl

```bash
curl -X POST http://localhost:8000/graphql \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-jwt-token" \
  -d '{"query": "query { me { pseudo } }"}'
```

---

## 🗂️ Structure du Projet

```
backend/
├── src/
│   ├── auth/                   # Authentification JWT
│   │   ├── jwt.py
│   │   ├── password.py
│   │   └── dependencies.py
│   ├── config/                 # Configuration
│   │   ├── settings.py
│   │   └── database.py
│   ├── models/                 # Modèles SQLAlchemy
│   │   ├── user.py
│   │   ├── citation.py
│   │   ├── comment.py
│   │   ├── subscription.py
│   │   └── ai_reformulation.py
│   ├── schemas/                # Types GraphQL (Strawberry)
│   │   ├── user_schema.py
│   │   ├── citation_schema.py
│   │   ├── comment_schema.py
│   │   ├── subscription_schema.py
│   │   └── ai_reformulation_schema.py
│   ├── resolvers/              # Resolvers GraphQL
│   │   ├── query.py
│   │   └── mutation.py
│   └── main.py                 # Point d'entrée FastAPI
├── scripts/                    # Scripts utilitaires
│   ├── migrate_db.py          # Migration de la BDD
│   └── seed_db.py             # Données de test
├── .env                        # Variables d'environnement
├── requirements.txt            # Dépendances Python
├── run.py                      # Script de lancement
└── POSTMAN_GUIDE.md           # Guide de test complet
```

---

## 🧪 Tests

### Données de Test

Si vous avez exécuté `seed_db.py`, utilisez ces identifiants :

**Email**: `john@example.com`
**Password**: `password123`

---

## 🔒 Sécurité

- Hachage des mots de passe avec bcrypt
- Tokens JWT avec expiration (30 jours)
- Validation des inputs avec Strawberry/Pydantic
- Protection contre l'injection SQL (ORM SQLAlchemy)
- CORS configuré

---

## 🚢 Déploiement

### Variables d'Environnement Requises

```env
DATABASE_URL=postgresql://...
JWT_SECRET=your-secret-key
JWT_ALGORITHM=HS256
JWT_EXPIRATION_DAYS=30
DEBUG=False
CORS_ORIGINS=["https://your-frontend.com"]
```

### Déploiement sur Railway/Render/Heroku

1. Configurez les variables d'environnement
2. Installez les dépendances : `pip install -r requirements.txt`
3. Migrez la BDD : `python scripts/migrate_db.py`
4. Lancez l'app : `uvicorn src.main:app --host 0.0.0.0 --port $PORT`

---

## 🐛 Dépannage

### Erreur de connexion à la base de données
- Vérifiez `DATABASE_URL` dans `.env`
- Vérifiez que NeonDB est accessible
- Vérifiez votre connexion internet

### Erreur "Module not found"
- Vérifiez que l'environnement virtuel est activé
- Réinstallez les dépendances : `pip install -r requirements.txt`

### Erreur de token JWT
- Vérifiez `JWT_SECRET` dans `.env`
- Vérifiez le format du header : `Authorization: Bearer TOKEN`
- Reconnectez-vous pour obtenir un nouveau token

---

## 📊 Changelog v2.0

### Changements Majeurs

**Tables:**
- ✅ Renommé `quotes` → `citations`
- ✅ Renommé `username` → `pseudo`
- ✅ Ajouté `author_name` et `author_avatar_url` dans citations
- ✅ Ajouté table `subscriptions`
- ❌ Supprimé table `likes` (feature retirée)

**Champs:**
- ✅ `citations.user_id` est maintenant **nullable**
- ✅ Renommé `content` → `msg` dans citations
- ✅ Renommé `quote_id` → `citation_id` dans comments

**Resolvers:**
- ✅ Nouveau : `quotesFeed` (remplace `quotes`)
- ✅ Nouveau : `setDailyCitation`
- ✅ Mis à jour : `createCitation` (supporte citations réelles)
- ✅ Renommé : `commentQuote` → `commentCitation`
- ✅ Renommé : `reformulateQuote` → `reformulateCitation`
- ❌ Supprimé : `likeQuote`, `unlikeQuote`

---

## 🎯 Roadmap

### Phase 1: Setup & Migration ✅
- [x] Nouveau schéma de base de données
- [x] Migration des modèles
- [x] Migration des schemas GraphQL
- [x] Migration des resolvers

### Phase 2: Tests & Validation 🔄
- [ ] Tests unitaires
- [ ] Tests d'intégration
- [ ] Validation complète de l'API

### Phase 3: Intégration IA 📋
- [ ] Intégration OpenAI/Claude API
- [ ] Gestion des quotas IA
- [ ] Rate limiting

### Phase 4: Features Avancées 📋
- [ ] Système de notifications
- [ ] Recherche de citations
- [ ] Tags et catégories
- [ ] Modération

---

## 📞 Support

- **Documentation API**: [POSTMAN_GUIDE.md](POSTMAN_GUIDE.md)
- **Guide de démarrage**: [START_HERE.md](START_HERE.md)
- **Roadmap**: [ROADMAP.md](ROADMAP.md)

---

## 📄 Licence

MIT License

---

**Construit avec ❤️ pour Quoday**

*Version 2.0 - Nouveau schéma de base de données*
*Dernière mise à jour : 2026-01-27*
