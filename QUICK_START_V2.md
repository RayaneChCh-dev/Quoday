# 🚀 Quoday Backend v2.0 - Démarrage Rapide

## ✅ Migration Terminée !

Le backend a été **entièrement refait** selon le nouveau schéma.

---

## 📋 En 3 Commandes

```bash
# 1. Migrer la base de données
cd backend
python scripts/migrate_db.py

# 2. Peupler avec des données de test (optionnel)
python scripts/seed_db.py

# 3. Lancer le serveur
python run.py
```

**Serveur sur**: http://localhost:8000/graphql

---

## 🧪 Test Rapide (30 secondes)

### 1. Ouvrir
http://localhost:8000/graphql

### 2. S'inscrire
```graphql
mutation {
  register(input: {
    pseudo: "test"
    email: "test@test.com"
    password: "test123"
  }) {
    token
    user { pseudo }
  }
}
```

### 3. Copier le token et configurer
En bas: HTTP HEADERS
```json
{"Authorization": "Bearer TOKEN_ICI"}
```

### 4. Créer une citation
```graphql
mutation {
  createCitation(input: {
    msg: "Hello Quoday v2!"
  }) {
    id
    msg
  }
}
```

### 5. Voir le feed
```graphql
query {
  quotesFeed(limit: 10) {
    msg
    user { pseudo }
  }
}
```

✅ **Ça marche ! Le backend v2.0 est opérationnel.**

---

## 📚 Documentation Complète

- **Guide de test**: [backend/POSTMAN_GUIDE.md](backend/POSTMAN_GUIDE.md)
- **README**: [backend/README.md](backend/README.md)
- **Roadmap**: [backend/ROADMAP.md](backend/ROADMAP.md)
- **Migration détaillée**: [MIGRATION_V2_COMPLETE.md](MIGRATION_V2_COMPLETE.md)

---

## 🔑 Identifiants de Test (si seed_db.py exécuté)

**Email**: `john@example.com`
**Password**: `password123`

---

## 📊 Nouveau Schéma

**Tables:**
- `users` (avec **pseudo**)
- `citations` (avec **user_id nullable** + **author_name**)
- `comments` (avec **citation_id**)
- `subscriptions` (free/premium)
- `ai_reformulations`

**Changements:**
- ✅ `quotes` → `citations`
- ✅ `username` → `pseudo`
- ✅ `content` → `msg`
- ✅ Citations réelles (personnalités) supportées
- ❌ Likes supprimés

---

## 🎯 API GraphQL

**Queries:**
- `dailyQuote`
- `quotesFeed(limit, offset)`
- `user(userId)`
- `comments(citationId)`
- `me`

**Mutations:**
- `register`
- `login`
- `createCitation`
- `commentCitation`
- `setDailyCitation`
- `reformulateCitation` (mock IA)

---

**Version**: 2.0.0
**Date**: 2026-01-27
**Status**: ✅ Opérationnel

🎉 **Bon développement !**
