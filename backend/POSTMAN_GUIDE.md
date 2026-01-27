# Guide de Test GraphQL - Quoday API

Ce guide contient toutes les requêtes GraphQL pour tester l'API Quoday.

**URL de l'API**: `http://localhost:8000/graphql`

**GraphQL Playground**: Ouvrez `http://localhost:8000/graphql` dans votre navigateur pour une interface interactive.

---

## 🔐 1. Inscription (Register)

### Mutation: `register`

```graphql
mutation {
  register(input: {
    pseudo: "testuser"
    email: "test@example.com"
    password: "password123"
    avatarUrl: "https://i.pravatar.cc/150?img=5"
  }) {
    token
    user {
      id
      pseudo
      email
      avatarUrl
      createdAt
    }
  }
}
```

**Réponse attendue:**
```json
{
  "data": {
    "register": {
      "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "user": {
        "id": "uuid-here",
        "pseudo": "testuser",
        "email": "test@example.com",
        "avatarUrl": "https://i.pravatar.cc/150?img=5",
        "createdAt": "2026-01-27T..."
      }
    }
  }
}
```

**⚠️ IMPORTANT**: Copiez le `token` de la réponse !

---

## 🔑 2. Connexion (Login)

### Mutation: `login`

```graphql
mutation {
  login(input: {
    email: "test@example.com"
    password: "password123"
  }) {
    token
    user {
      id
      pseudo
      email
      avatarUrl
    }
  }
}
```

**Réponse attendue:**
```json
{
  "data": {
    "login": {
      "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "user": {
        "id": "uuid-here",
        "pseudo": "testuser",
        "email": "test@example.com",
        "avatarUrl": "https://i.pravatar.cc/150?img=5"
      }
    }
  }
}
```

**⚠️ IMPORTANT**: Copiez le `token` et configurez l'authentification.

---

## 🔒 Configuration de l'Authentification

Pour les requêtes suivantes, vous devez ajouter le header d'authentification :

**Dans GraphQL Playground:**
- Cliquez sur "HTTP HEADERS" en bas
- Ajoutez:
```json
{
  "Authorization": "Bearer VOTRE_TOKEN_ICI"
}
```

**Avec Postman:**
- Onglet "Headers"
- Clé: `Authorization`
- Valeur: `Bearer VOTRE_TOKEN_ICI`

---

## 📝 3. Créer une Citation Utilisateur

### Mutation: `createCitation` (avec auth)

```graphql
mutation {
  createCitation(input: {
    msg: "Le code est une poésie que seuls les développeurs peuvent lire."
  }) {
    id
    msg
    createdAt
    userId
    authorName
    isDaily
    user {
      pseudo
      avatarUrl
    }
    commentsCount
  }
}
```

**Réponse attendue:**
```json
{
  "data": {
    "createCitation": {
      "id": "uuid-here",
      "msg": "Le code est une poésie que seuls les développeurs peuvent lire.",
      "createdAt": "2026-01-27T...",
      "userId": "user-uuid",
      "authorName": null,
      "isDaily": false,
      "user": {
        "pseudo": "testuser",
        "avatarUrl": "https://i.pravatar.cc/150?img=5"
      },
      "commentsCount": 0
    }
  }
}
```

**⚠️ IMPORTANT**: Copiez l'`id` de la citation pour les tests suivants !

---

## 🌟 4. Créer une Citation Réelle (Personnalité)

### Mutation: `createCitation` (citation réelle)

**Note**: Cette requête peut être faite sans authentification si `authorName` est fourni.

```graphql
mutation {
  createCitation(input: {
    msg: "L'imagination est plus importante que le savoir."
    authorName: "Albert Einstein"
    authorAvatarUrl: "https://i.pravatar.cc/150?img=20"
    isDaily: false
  }) {
    id
    msg
    createdAt
    userId
    authorName
    authorAvatarUrl
    isDaily
    commentsCount
  }
}
```

**Réponse attendue:**
```json
{
  "data": {
    "createCitation": {
      "id": "uuid-here",
      "msg": "L'imagination est plus importante que le savoir.",
      "createdAt": "2026-01-27T...",
      "userId": null,
      "authorName": "Albert Einstein",
      "authorAvatarUrl": "https://i.pravatar.cc/150?img=20",
      "isDaily": false,
      "commentsCount": 0
    }
  }
}
```

---

## 📅 5. Définir une Citation du Jour

### Mutation: `setDailyCitation` (avec auth)

```graphql
mutation {
  setDailyCitation(citationId: "CITATION_ID_ICI") {
    id
    msg
    isDaily
    authorName
  }
}
```

**Remplacez** `CITATION_ID_ICI` par l'ID d'une citation existante.

**Réponse attendue:**
```json
{
  "data": {
    "setDailyCitation": {
      "id": "citation-uuid",
      "msg": "...",
      "isDaily": true,
      "authorName": "..."
    }
  }
}
```

---

## 📖 6. Récupérer la Citation du Jour

### Query: `dailyQuote`

**Note**: Pas d'authentification requise.

```graphql
query {
  dailyQuote {
    id
    msg
    createdAt
    authorName
    authorAvatarUrl
    userId
    isDaily
    user {
      pseudo
      avatarUrl
    }
    commentsCount
  }
}
```

**Réponse attendue:**
```json
{
  "data": {
    "dailyQuote": {
      "id": "uuid-here",
      "msg": "La vie est ce qui se passe pendant que vous êtes occupé à faire d'autres plans.",
      "createdAt": "2026-01-27T...",
      "authorName": "John Lennon",
      "authorAvatarUrl": "https://i.pravatar.cc/150?img=10",
      "userId": null,
      "isDaily": true,
      "user": null,
      "commentsCount": 2
    }
  }
}
```

---

## 📜 7. Récupérer le Feed de Citations

### Query: `quotesFeed`

**Note**: Pas d'authentification requise.

```graphql
query {
  quotesFeed(limit: 10, offset: 0) {
    id
    msg
    createdAt
    authorName
    authorAvatarUrl
    userId
    isDaily
    user {
      pseudo
      avatarUrl
    }
    commentsCount
  }
}
```

**Paramètres:**
- `limit`: Nombre de citations à retourner (défaut: 20)
- `offset`: Nombre de citations à sauter (défaut: 0)

**Réponse attendue:**
```json
{
  "data": {
    "quotesFeed": [
      {
        "id": "uuid-1",
        "msg": "...",
        "createdAt": "2026-01-27T...",
        "authorName": null,
        "authorAvatarUrl": null,
        "userId": "user-uuid",
        "isDaily": false,
        "user": {
          "pseudo": "testuser",
          "avatarUrl": "..."
        },
        "commentsCount": 0
      },
      {
        "id": "uuid-2",
        "msg": "...",
        "createdAt": "2026-01-27T...",
        "authorName": "Albert Einstein",
        "authorAvatarUrl": "...",
        "userId": null,
        "isDaily": false,
        "user": null,
        "commentsCount": 3
      }
    ]
  }
}
```

---

## 💬 8. Commenter une Citation

### Mutation: `commentCitation` (avec auth)

```graphql
mutation {
  commentCitation(input: {
    citationId: "CITATION_ID_ICI"
    content: "Excellente citation ! 💯"
  }) {
    id
    content
    createdAt
    userId
    citationId
    user {
      pseudo
      avatarUrl
    }
  }
}
```

**Remplacez** `CITATION_ID_ICI` par l'ID d'une citation.

**Réponse attendue:**
```json
{
  "data": {
    "commentCitation": {
      "id": "comment-uuid",
      "content": "Excellente citation ! 💯",
      "createdAt": "2026-01-27T...",
      "userId": "user-uuid",
      "citationId": "citation-uuid",
      "user": {
        "pseudo": "testuser",
        "avatarUrl": "..."
      }
    }
  }
}
```

---

## 💭 9. Récupérer les Commentaires d'une Citation

### Query: `comments`

**Note**: Pas d'authentification requise.

```graphql
query {
  comments(citationId: "CITATION_ID_ICI") {
    id
    content
    createdAt
    user {
      pseudo
      avatarUrl
    }
  }
}
```

**Remplacez** `CITATION_ID_ICI` par l'ID d'une citation.

**Réponse attendue:**
```json
{
  "data": {
    "comments": [
      {
        "id": "comment-uuid-1",
        "content": "Excellente citation ! 💯",
        "createdAt": "2026-01-27T...",
        "user": {
          "pseudo": "testuser",
          "avatarUrl": "..."
        }
      },
      {
        "id": "comment-uuid-2",
        "content": "Tellement vrai ! 🔥",
        "createdAt": "2026-01-27T...",
        "user": {
          "pseudo": "alice_wonder",
          "avatarUrl": "..."
        }
      }
    ]
  }
}
```

---

## 👤 10. Récupérer un Utilisateur

### Query: `user`

**Note**: Pas d'authentification requise.

```graphql
query {
  user(userId: "USER_ID_ICI") {
    id
    pseudo
    email
    avatarUrl
    createdAt
  }
}
```

**Remplacez** `USER_ID_ICI` par l'ID d'un utilisateur.

**Réponse attendue:**
```json
{
  "data": {
    "user": {
      "id": "user-uuid",
      "pseudo": "testuser",
      "email": "test@example.com",
      "avatarUrl": "...",
      "createdAt": "2026-01-27T..."
    }
  }
}
```

---

## 🔍 11. Récupérer l'Utilisateur Connecté

### Query: `me`

**Note**: Authentification requise.

```graphql
query {
  me {
    id
    pseudo
    email
    avatarUrl
    createdAt
  }
}
```

**Réponse attendue:**
```json
{
  "data": {
    "me": {
      "id": "user-uuid",
      "pseudo": "testuser",
      "email": "test@example.com",
      "avatarUrl": "...",
      "createdAt": "2026-01-27T..."
    }
  }
}
```

---

## 📦 Collection Postman

Pour importer dans Postman :

1. Créer une nouvelle collection "Quoday API"
2. Ajouter une variable d'environnement `token`
3. Après login/register, sauvegarder le token :
   ```javascript
   // Dans Tests (onglet Postman)
   var jsonData = pm.response.json();
   pm.environment.set("token", jsonData.data.login.token);
   ```
4. Utiliser `{{token}}` dans les headers

---

## 🔄 Scénario de Test Complet

1. **Register** → Récupérer le token
2. **Configurer l'auth** avec le token
3. **Create Citation** (utilisateur) → Récupérer l'ID
4. **Create Citation** (réelle avec author_name)
5. **Set Daily Citation** sur une citation
6. **Get Daily Quote** → Vérifier la citation du jour
7. **Comment Citation** sur une citation
8. **Get Comments** de cette citation
9. **Get Quotes Feed** → Voir toutes les citations

---

## 🐛 Gestion des Erreurs

### Erreur : Non authentifié
```json
{
  "errors": [
    {
      "message": "Authentication required",
      "path": ["createCitation"]
    }
  ]
}
```
**Solution**: Vérifiez le header `Authorization: Bearer TOKEN`

### Erreur : Token invalide
```json
{
  "errors": [
    {
      "message": "Invalid token",
      "path": ["me"]
    }
  ]
}
```
**Solution**: Reconnectez-vous pour obtenir un nouveau token

### Erreur : Citation non trouvée
```json
{
  "errors": [
    {
      "message": "Citation not found",
      "path": ["commentCitation"]
    }
  ]
}
```
**Solution**: Vérifiez que l'ID de la citation existe

---

## ✅ Checklist de Test

- [ ] Register fonctionne
- [ ] Login fonctionne et retourne un token
- [ ] Create Citation (utilisateur) fonctionne avec auth
- [ ] Create Citation (réelle) fonctionne avec author_name
- [ ] Set Daily Citation fonctionne
- [ ] Daily Quote retourne la bonne citation
- [ ] Quotes Feed retourne plusieurs citations
- [ ] Comment Citation fonctionne avec auth
- [ ] Get Comments retourne les commentaires
- [ ] Get User retourne les infos utilisateur
- [ ] Me retourne l'utilisateur connecté
- [ ] Reformulate Citation fonctionne (mock)

---

**Documentation générée pour Quoday Backend v2.0**
*Date : 2026-01-27*
