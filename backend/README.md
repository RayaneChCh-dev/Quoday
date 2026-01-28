# Quoday Backend - GraphQL API

Backend **FastAPI + Strawberry GraphQL** pour Quoday, une plateforme sociale de partage de citations.

## 🏗️ Architecture

### Stack Technique

- **Framework**: FastAPI 0.109.0
- **GraphQL**: Strawberry GraphQL 0.219.0
- **ORM**: SQLAlchemy 2.0.25
- **Database**: PostgreSQL (via NeonDB ou local)
- **Auth**: JWT (PyJWT 2.8.0) + BCrypt 4.1.2
- **Server**: Uvicorn (ASGI)

### Structure du Projet

```
backend/
├── src/
│   ├── main.py                      # Point d'entrée FastAPI + GraphQL
│   ├── config/                      # Configuration
│   │   ├── settings.py              # Settings (Pydantic)
│   │   └── database.py              # SQLAlchemy config
│   ├── models/                      # Models SQLAlchemy
│   │   ├── user.py
│   │   ├── citation.py
│   │   ├── comment.py
│   │   └── subscription.py
│   ├── schemas/                     # Schémas GraphQL (Strawberry)
│   │   ├── user_schema.py
│   │   ├── citation_schema.py
│   │   ├── comment_schema.py
│   │   └── subscription_schema.py
│   ├── resolvers/                   # Resolvers GraphQL (async)
│   │   ├── query.py                 # Queries GraphQL
│   │   └── mutation.py              # Mutations GraphQL
│   ├── graphql/                     # GraphQL middleware & helpers
│   │   ├── context.py               # Context middleware (auth)
│   │   └── converters.py            # Helpers de conversion
│   └── auth/                        # Authentification
│       ├── jwt.py                   # JWT tokens
│       ├── password.py              # BCrypt hashing
│       └── dependencies.py          # (legacy - non utilisé)
├── tests/                           # Tests
├── requirements.txt                 # Dépendances pip
├── pyproject.toml                   # Configuration Poetry
├── docker-compose.yml               # Docker setup
├── .env.example                     # Variables d'environnement
└── README.md                        # Ce fichier
```

---

## 🚀 Installation & Lancement

### 1. Prérequis

- Python 3.11+
- PostgreSQL 15+ (ou NeonDB)
- Poetry (optionnel) ou pip

### 2. Installation

```bash
# Cloner le repo
cd backend

# Installer les dépendances
pip install -r requirements.txt
# OU avec Poetry
poetry install

# Copier le fichier .env
cp .env.example .env
# Éditer .env avec vos credentials
```

### 3. Configuration (.env)

```env
# Application
APP_NAME=Quoday API
APP_VERSION=1.0.0
DEBUG=True

# Database (PostgreSQL)
DATABASE_URL=postgresql://user:password@host:5432/dbname

# JWT Authentication
JWT_SECRET=your-super-secret-jwt-key-change-this-in-production
JWT_ALGORITHM=HS256
JWT_EXPIRATION_DAYS=30

# External APIs (optionnel)
API_NINJAS_KEY=your-api-ninjas-key-here

# CORS
CORS_ORIGINS=["http://localhost:3000", "http://localhost:8081"]
```

### 4. Lancement

```bash
# Méthode 1: Directement avec Python
python -m src.main

# Méthode 2: Avec uvicorn
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# Méthode 3: Avec le script run.py
python run.py

# Méthode 4: Avec Docker Compose
docker-compose up
```

### 5. Accéder à l'API

- **GraphQL Playground**: [http://localhost:8000/graphql](http://localhost:8000/graphql)
- **GraphQL Test UI**: [http://localhost:8000/test](http://localhost:8000/test)
- **Health Check**: [http://localhost:8000/health](http://localhost:8000/health)
- **API Docs (FastAPI)**: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🔐 Authentification

### Système JWT

L'authentification utilise des **JWT tokens** avec injection automatique dans le GraphQL context.

#### Flow d'authentification

1. **Inscription**: Mutation `register` → retourne un JWT token
2. **Connexion**: Mutation `login` → retourne un JWT token
3. **Requêtes authentifiées**: Ajouter le header `Authorization: Bearer <token>`

#### Middleware GraphQL

Le middleware GraphQL (`get_graphql_context`) injecte automatiquement:

```python
@dataclass
class GraphQLContext:
    request: Request              # FastAPI Request
    db: Session                   # SQLAlchemy Session
    current_user: Optional[User]  # User authentifié (ou None)
```

**Avantages**:
- ✅ Décodage JWT automatique
- ✅ Plus besoin d'appeler `get_current_user()` manuellement
- ✅ `current_user` disponible dans tous les resolvers via `info.context.current_user`

#### Exemple d'utilisation

```python
# Dans un resolver
@strawberry.field
async def me(self, info: Info) -> Optional[UserType]:
    context: GraphQLContext = info.context
    # current_user est déjà injecté !
    return to_user_type(context.current_user)

# Pour forcer l'authentification
from ..graphql import require_auth

@strawberry.mutation
async def comment_citation(self, info: Info, input: CreateCommentInput) -> CommentType:
    context: GraphQLContext = info.context
    # Lève une exception si non authentifié
    user = require_auth(context)
    # ...
```

### Google OAuth Authentication

En plus du login classique (email + password), Quoday supporte **Google OAuth2** pour une connexion simplifiée.

#### Configuration

1. **Créer un projet Google Cloud**:
   - Aller sur [Google Cloud Console](https://console.cloud.google.com/apis/credentials)
   - Créer des identifiants OAuth 2.0
   - Configurer les URI de redirection autorisés:
     - Développement: `http://localhost:8000/auth/google/callback`
     - Production: `https://your-domain.com/auth/google/callback`

2. **Configurer les variables d'environnement** dans `.env`:

```env
GOOGLE_CLIENT_ID=your-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-client-secret
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/google/callback
```

#### Méthode 1: REST Endpoints (Recommandé pour web)

**Flow OAuth classique**:

1. **Initier le login**: Rediriger l'utilisateur vers `/auth/google/login`

```bash
# Le frontend redirige vers:
GET http://localhost:8000/auth/google/login
```

2. **Callback Google**: L'utilisateur est automatiquement redirigé vers `/auth/google/callback` après authentification

3. **Recevoir le JWT**: Le callback retourne un JSON avec le token Quoday

```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "pseudo": "john_doe",
    "email": "john@gmail.com",
    "avatar_url": "https://lh3.googleusercontent.com/..."
  }
}
```

#### Méthode 2: GraphQL Mutation (Pour apps natives/SPAs)

**Alternative GraphQL** si votre frontend gère déjà le flow OAuth:

```graphql
mutation LoginWithGoogle {
  loginWithGoogle(input: { code: "4/0AY0e-..." }) {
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

**Logique métier**:
- Si l'email Google existe déjà dans la DB → **login** automatique
- Sinon → **création automatique du compte** (pseudo basé sur le nom Google)
- Génération d'un subscription "free" par défaut
- Retourne un JWT Quoday identique au login classique

**Exemple frontend (React)**:

```typescript
// 1. Obtenir le code d'autorisation Google
const googleAuthUrl = `https://accounts.google.com/o/oauth2/v2/auth?client_id=${GOOGLE_CLIENT_ID}&redirect_uri=${REDIRECT_URI}&response_type=code&scope=openid email profile`;
window.location.href = googleAuthUrl;

// 2. Après redirection, extraire le code et l'échanger
const urlParams = new URLSearchParams(window.location.search);
const code = urlParams.get('code');

const { data } = await client.mutate({
  mutation: LOGIN_WITH_GOOGLE,
  variables: { input: { code } }
});

// 3. Stocker le JWT token
localStorage.setItem('token', data.loginWithGoogle.token);
```

---

## 📡 API GraphQL

### Résumé de l'API

**Queries (6)**:
- `dailyQuote` - Citation du jour
- `quotesFeed(limit, offset)` - Feed paginé (legacy)
- `quotesFeedRelay(first, after)` - Feed avec pagination Relay (scroll infini) 🚀
- `user(userId)` - Utilisateur par ID
- `comments(citationId)` - Commentaires d'une citation
- `me` 🔒 - Utilisateur authentifié
- `mySubscription` 🔒 - Abonnement de l'utilisateur

**Mutations (12)**:
- `register(input)` - Inscription
- `login(input)` - Connexion
- `loginWithGoogle(input)` - Connexion avec Google OAuth
- `createCitation(input)` - Créer une citation
- `updateCitation(citationId, msg)` 🔒 - Modifier une citation
- `deleteCitation(citationId)` 🔒 - Supprimer une citation
- `commentCitation(input)` 🔒 - Commenter une citation
- `deleteComment(commentId)` 🔒 - Supprimer un commentaire
- `setDailyCitation(citationId)` 🔒 - Définir la citation du jour
- `reformulateCitation(input)` - Reformuler un texte avec IA
- `upgradeToPremium` 🔒 - Passer à l'abonnement premium
- `downgradeToFree` 🔒 - Repasser à l'abonnement gratuit

🔒 = Authentification requise

---

### Queries

#### `dailyQuote: CitationType`

Récupère la citation du jour (is_daily=True, la plus récente).

```graphql
query {
  dailyQuote {
    id
    msg
    authorName
    authorAvatarUrl
    isDaily
    createdAt
    commentsCount
    user {
      id
      pseudo
      avatarUrl
    }
  }
}
```

---

#### `quotesFeed(limit: Int = 20, offset: Int = 0): [CitationType!]!`

Feed paginé de citations (newest first) - **Legacy pagination**.

**Note**: Cette query est conservée pour rétrocompatibilité. Utilisez `quotesFeedRelay` pour le scroll infini.

```graphql
query {
  quotesFeed(limit: 10, offset: 0) {
    id
    msg
    authorName
    createdAt
    commentsCount
  }
}
```

---

#### `quotesFeedRelay(first: Int = 20, after: String): CitationConnection!` 🚀

**Feed paginé de citations avec pagination Relay - Scroll infini optimisé**

Pagination basée sur des cursors (spécification Relay) pour permettre le scroll infini performant dans l'app mobile/web.

**Avantages Relay**:
- ✅ Cursors opaques (pas d'exposition des offsets)
- ✅ Performance optimisée (limite les queries DB)
- ✅ `pageInfo` avec `hasNextPage` pour le scroll infini
- ✅ Compatible avec Apollo Client, Relay, URQL

```graphql
query {
  quotesFeedRelay(first: 10) {
    edges {
      node {
        id
        msg
        authorName
        authorAvatarUrl
        createdAt
        commentsCount
        user {
          pseudo
          avatarUrl
        }
      }
      cursor
    }
    pageInfo {
      hasNextPage
      hasPreviousPage
      startCursor
      endCursor
    }
  }
}
```

**Scroll infini** (utiliser `endCursor` comme `after` pour la page suivante):

```graphql
query {
  quotesFeedRelay(first: 10, after: "Q2l0YXRpb246MjAyNi0wMS0yOFQxMjozNDo1Ni4xMjM0NTY=") {
    edges {
      node {
        id
        msg
      }
      cursor
    }
    pageInfo {
      hasNextPage
      endCursor
    }
  }
}
```

---

#### `user(userId: UUID!): UserType`

Récupère un utilisateur par son ID.

```graphql
query {
  user(userId: "123e4567-e89b-12d3-a456-426614174000") {
    id
    pseudo
    email
    avatarUrl
    createdAt
  }
}
```

---

#### `comments(citationId: UUID!): [CommentType!]!`

Récupère les commentaires d'une citation.

```graphql
query {
  comments(citationId: "123e4567-e89b-12d3-a456-426614174000") {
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

---

#### `me: UserType` 🔒

Récupère l'utilisateur authentifié courant (requiert authentification).

```graphql
query {
  me {
    id
    pseudo
    email
    avatarUrl
  }
}
```

**Headers requis**:
```
Authorization: Bearer <jwt_token>
```

---

### Mutations

#### `register(input: RegisterInput!): LoginResponse!`

Inscription d'un nouvel utilisateur.

```graphql
mutation {
  register(input: {
    pseudo: "john_doe"
    email: "john@example.com"
    password: "SecurePass123!"
    avatarUrl: "https://example.com/avatar.jpg"  # optionnel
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

**Logique métier**:
- Hash du password avec BCrypt
- Création automatique d'une subscription "free"
- Génération du JWT token

---

#### `login(input: LoginInput!): LoginResponse!`

Connexion avec email et password.

```graphql
mutation {
  login(input: {
    email: "john@example.com"
    password: "SecurePass123!"
  }) {
    token
    user {
      id
      pseudo
      email
    }
  }
}
```

---

#### `createCitation(input: CreateCitationInput!): CitationType!`

Créer une nouvelle citation.

**Règle métier**:
- **Si authentifié**: citation utilisateur (`user_id` rempli)
- **Si `author_name` fourni sans auth**: citation réelle (`user_id` NULL)

```graphql
# Citation utilisateur (avec auth)
mutation {
  createCitation(input: {
    msg: "La vie est belle !"
  }) {
    id
    msg
    user {
      pseudo
    }
  }
}

# Citation réelle (sans auth, avec author_name)
mutation {
  createCitation(input: {
    msg: "To be or not to be"
    authorName: "William Shakespeare"
    authorAvatarUrl: "https://example.com/shakespeare.jpg"
  }) {
    id
    msg
    authorName
  }
}
```

**Headers (si authentifié)**:
```
Authorization: Bearer <jwt_token>
```

---

#### `commentCitation(input: CreateCommentInput!): CommentType!` 🔒

Commenter une citation (authentification requise).

```graphql
mutation {
  commentCitation(input: {
    citationId: "123e4567-e89b-12d3-a456-426614174000"
    content: "Super citation !"
  }) {
    id
    content
    createdAt
    user {
      pseudo
    }
  }
}
```

**Headers requis**:
```
Authorization: Bearer <jwt_token>
```

---

#### `mySubscription: SubscriptionType` 🔒

Récupère l'abonnement de l'utilisateur authentifié (free/premium).

```graphql
query {
  mySubscription {
    id
    userId
    plan
    startedAt
    endsAt
  }
}
```

**Headers requis**:
```
Authorization: Bearer <jwt_token>
```

---

### Mutations

#### `setDailyCitation(citationId: UUID!): CitationType!` 🔒

Définir une citation comme citation du jour (authentification requise).

**Logique métier**:
- Enlève `is_daily` de toutes les autres citations
- Définit `is_daily=True` sur la citation spécifiée

```graphql
mutation {
  setDailyCitation(citationId: "123e4567-e89b-12d3-a456-426614174000") {
    id
    msg
    isDaily
  }
}
```

**Headers requis**:
```
Authorization: Bearer <jwt_token>
```

---

#### `updateCitation(citationId: UUID!, msg: String!): CitationType!` 🔒

Mettre à jour une citation (auteur uniquement).

Seul l'auteur de la citation peut la modifier.

```graphql
mutation {
  updateCitation(
    citationId: "123e4567-e89b-12d3-a456-426614174000"
    msg: "Nouveau texte de la citation"
  ) {
    id
    msg
    updatedAt
  }
}
```

**Headers requis**:
```
Authorization: Bearer <jwt_token>
```

---

#### `deleteCitation(citationId: UUID!): Boolean!` 🔒

Supprimer une citation (auteur uniquement).

Seul l'auteur peut supprimer sa citation. Les commentaires associés sont supprimés automatiquement (cascade).

```graphql
mutation {
  deleteCitation(citationId: "123e4567-e89b-12d3-a456-426614174000")
}
```

**Headers requis**:
```
Authorization: Bearer <jwt_token>
```

**Retourne**: `true` si la suppression a réussi

---

#### `deleteComment(commentId: UUID!): Boolean!` 🔒

Supprimer un commentaire (auteur uniquement).

Seul l'auteur du commentaire peut le supprimer.

```graphql
mutation {
  deleteComment(commentId: "123e4567-e89b-12d3-a456-426614174000")
}
```

**Headers requis**:
```
Authorization: Bearer <jwt_token>
```

**Retourne**: `true` si la suppression a réussi

---

#### `reformulateCitation(input: ReformulateInput!): ReformulateResponse!`

Reformuler un texte avec un ton spécifique (IA simplifiée).

Transforme un texte selon le ton demandé. Mock pour l'instant (peut être connecté à OpenAI/Claude API).

**Tones disponibles**:
- `humoristique`: Ajoute de l'humour
- `sarcastique`: Ton sarcastique
- `sérieux`: Ton professionnel
- `poétique`: Style poétique
- `calme`: Ton apaisant
- `inspirant`: Motivant et inspirant
- `philosophique`: Réflexion profonde

```graphql
mutation {
  reformulateCitation(input: {
    text: "La vie est courte"
    tone: "inspirant"
  }) {
    originalText
    reformulatedText
    tone
  }
}
```

**Exemple de réponse**:
```json
{
  "data": {
    "reformulateCitation": {
      "originalText": "La vie est courte",
      "reformulatedText": "💪 Souvenez-vous : La vie est courte Vous êtes capable de grandes choses !",
      "tone": "inspirant"
    }
  }
}
```

**Note**: Cette mutation ne nécessite pas d'authentification pour l'instant (peut être changé pour les abonnés premium).

---

#### `upgradeToPremium: SubscriptionType!` 🔒

Passer à l'abonnement premium (sans paiement pour MVP).

Met à jour l'abonnement de l'utilisateur de "free" à "premium". Dans un système réel, cette mutation serait appelée après un paiement Stripe réussi. Pour le MVP, c'est un upgrade direct sans vérification de paiement.

```graphql
mutation {
  upgradeToPremium {
    id
    userId
    plan
    startedAt
    endsAt
  }
}
```

**Headers requis**:
```
Authorization: Bearer <jwt_token>
```

**Exemple de réponse**:
```json
{
  "data": {
    "upgradeToPremium": {
      "id": "123e4567-e89b-12d3-a456-426614174000",
      "userId": "789e4567-e89b-12d3-a456-426614174000",
      "plan": "premium",
      "startedAt": "2026-01-28T10:30:00Z",
      "endsAt": null
    }
  }
}
```

**Erreurs possibles**:
- `Already subscribed to premium` - L'utilisateur est déjà premium
- `Authentication required` - Pas de token JWT fourni

---

#### `downgradeToFree: SubscriptionType!` 🔒

Repasser à l'abonnement gratuit.

Met à jour l'abonnement de l'utilisateur de "premium" à "free". Équivalent à une annulation d'abonnement.

```graphql
mutation {
  downgradeToFree {
    id
    userId
    plan
    startedAt
    endsAt
  }
}
```

**Headers requis**:
```
Authorization: Bearer <jwt_token>
```

**Exemple de réponse**:
```json
{
  "data": {
    "downgradeToFree": {
      "id": "123e4567-e89b-12d3-a456-426614174000",
      "userId": "789e4567-e89b-12d3-a456-426614174000",
      "plan": "free",
      "startedAt": "2026-01-28T11:00:00Z",
      "endsAt": null
    }
  }
}
```

**Erreurs possibles**:
- `Already on free plan` - L'utilisateur est déjà en free
- `Authentication required` - Pas de token JWT fourni

---

## 🗄️ Modèles de Données

### User

```python
id: UUID (primary key)
pseudo: String(50) [UNIQUE, INDEXED]
email: String(255) [UNIQUE, INDEXED]
password_hash: String(255)
avatar_url: String(500) [NULLABLE]
created_at: DateTime

# Relations
citations: one-to-many → Citation
comments: one-to-many → Comment
subscriptions: one-to-many → Subscription
```

---

### Citation

**Règle métier importante**:
- `user_id IS NULL` → citation réelle (personnalité, API)
- `user_id IS NOT NULL` → citation créée par un utilisateur

```python
id: UUID (primary key)
msg: Text
created_at: DateTime [INDEXED]
user_id: UUID [NULLABLE, FOREIGN KEY → User.id, INDEXED]
author_name: String(255) [NULLABLE]
author_avatar_url: String(500) [NULLABLE]
is_daily: Boolean [DEFAULT: False, INDEXED]

# Relations
user: many-to-one → User [NULLABLE]
comments: one-to-many → Comment
```

---

### Comment

```python
id: UUID (primary key)
user_id: UUID [FOREIGN KEY → User.id, INDEXED]
citation_id: UUID [FOREIGN KEY → Citation.id, INDEXED]
content: Text
created_at: DateTime [INDEXED]

# Relations
user: many-to-one → User
citation: many-to-one → Citation
```

---

### Subscription

```python
id: UUID (primary key)
user_id: UUID [FOREIGN KEY → User.id, INDEXED]
plan: String(50) [DEFAULT: "free"]  # "free" ou "premium"
started_at: DateTime
ends_at: DateTime [NULLABLE]  # NULL = illimité ou free

# Relations
user: many-to-one → User
```

---

## 🧪 Tests

Le backend inclut une suite de tests complète utilisant **pytest** + **pytest-asyncio** + **TestClient**.

### Structure des tests

```
tests/
├── conftest.py              # Fixtures pytest (client, db_session, users, tokens)
├── test_auth.py             # Tests d'authentification (register, login, me)
├── test_subscription.py     # Tests d'abonnement (upgrade, downgrade, flow)
└── test_quotes.py           # Tests de citations (CRUD, comments)
```

### Lancer les tests

```bash
# Installer les dépendances de test
pip install pytest pytest-asyncio pytest-cov

# Lancer tous les tests
pytest

# Lancer avec verbose
pytest -v

# Lancer avec coverage
pytest --cov=src tests/

# Lancer un fichier de tests spécifique
pytest tests/test_auth.py

# Lancer un test spécifique
pytest tests/test_subscription.py::test_upgrade_to_premium_success

# Lancer avec affichage des print
pytest -s
```

### Tests couverts

#### Authentification (`test_auth.py`)
- ✅ Registration avec validation (email/pseudo uniques)
- ✅ Login avec credentials valides/invalides
- ✅ Query `me` avec et sans authentification
- ✅ Vérification des JWT tokens

#### Abonnements (`test_subscription.py`)
- ✅ Query `mySubscription` pour free/premium
- ✅ Mutation `upgradeToPremium` (free → premium)
- ✅ Mutation `downgradeToFree` (premium → free)
- ✅ Gestion des erreurs (déjà premium, déjà free, non authentifié)
- ✅ Flow complet: free → premium → free
- ✅ Création automatique de subscription lors du register

#### Citations (`test_quotes.py`)
- Tests à implémenter pour CRUD citations
- Tests des commentaires

### Fixtures disponibles

```python
# Fixtures principales dans conftest.py
- client: TestClient FastAPI avec DB override
- db_session: Session SQLAlchemy pour tests
- sample_user: User "testuser" avec plan "free"
- premium_user: User "premiumuser" avec plan "premium"
- auth_token: JWT token pour sample_user
- premium_auth_token: JWT token pour premium_user
- sample_citation: Citation de test
- sample_comment: Comment de test
```

### Exemple d'utilisation

```python
def test_upgrade_to_premium_success(client, auth_token):
    """Test upgrading from free to premium"""
    query = """
    mutation {
        upgradeToPremium {
            plan
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query},
        headers={"Authorization": f"Bearer {auth_token}"}
    )

    data = response.json()
    assert data["data"]["upgradeToPremium"]["plan"] == "premium"
```

---

## 🐳 Docker

```bash
# Lancer avec Docker Compose
docker-compose up

# Build uniquement
docker-compose build

# Logs
docker-compose logs -f api

# Arrêter
docker-compose down
```

**Services**:
- `api` (quoday-backend) → Port 8000
- `db` (quoday-postgres) → Port 5432
- `redis` (optionnel) → Port 6379

---

## 📚 Philosophie GraphQL Appliquée

### ✅ Ce qui a été implémenté

1. **Tous les resolvers sont async**
   - Utilisation de `async def` partout
   - Meilleure performance pour les I/O (DB, API)

2. **Middleware d'authentification GraphQL**
   - Injection automatique de `current_user` dans le context
   - Plus besoin d'appeler manuellement `get_current_user()` dans chaque resolver

3. **Helpers de conversion**
   - Réduction de la duplication de code
   - Fonctions `to_user_type()`, `to_citation_type()`, `to_comment_type()`, `to_citation_node()`

4. **Resolvers custom seulement pour la logique métier**
   - `register`: hash password, création subscription
   - `login`: vérification password, génération JWT
   - `setDailyCitation`: logique métier spécifique
   - `createCitation`: règles métier (user vs real citation)

5. **Schema déclaratif et minimal**
   - Types GraphQL bien définis (Strawberry)
   - Separation of concerns (models, schemas, resolvers)

6. **Pagination Relay (spécification officielle)**
   - `CitationNode` implémente l'interface `relay.Node`
   - `CitationConnection` et `CitationEdge` pour la pagination avec cursors
   - `quotesFeedRelay` : pagination optimisée pour le scroll infini
   - Cursors basés sur timestamp (performant, pas d'offset)
   - Compatible avec Apollo Client, Relay, URQL

---

## 🔧 Configuration Avancée

### CORS

Par défaut, CORS accepte toutes les origines (`["*"]`). En production, configurer dans `.env`:

```env
CORS_ORIGINS=["https://quoday.com", "https://app.quoday.com"]
```

### JWT

- **Algorithme**: HS256 (configurable)
- **Expiration**: 30 jours par défaut (configurable dans `.env`)
- **Secret**: À changer en production dans `JWT_SECRET`

### Database

Pour utiliser NeonDB (PostgreSQL serverless):

```env
DATABASE_URL=postgresql://user:password@ep-xxx-xxx.region.aws.neon.tech/dbname?sslmode=require
```

---

## 📝 Exemples de Requêtes

### Flow Complet: Inscription → Connexion → Créer Citation → Commenter

```graphql
# 1. Inscription
mutation {
  register(input: {
    pseudo: "alice"
    email: "alice@example.com"
    password: "Alice123!"
  }) {
    token
    user {
      id
      pseudo
    }
  }
}
# Réponse: { "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." }

# 2. Connexion (si déjà inscrit)
mutation {
  login(input: {
    email: "alice@example.com"
    password: "Alice123!"
  }) {
    token
  }
}

# 3. Créer une citation (avec header Authorization)
mutation {
  createCitation(input: {
    msg: "Carpe Diem !"
  }) {
    id
    msg
    user {
      pseudo
    }
  }
}

# 4. Commenter une citation
mutation {
  commentCitation(input: {
    citationId: "123e4567-e89b-12d3-a456-426614174000"
    content: "J'adore cette citation !"
  }) {
    id
    content
  }
}

# 5. Récupérer le feed
query {
  quotesFeed(limit: 10) {
    id
    msg
    authorName
    commentsCount
  }
}
```

---

### Pagination Relay: Scroll Infini

La pagination Relay permet d'implémenter le scroll infini dans l'app mobile/web avec des performances optimales.

```graphql
# Première requête: récupérer les 10 premières citations
query {
  quotesFeedRelay(first: 10) {
    edges {
      node {
        id
        msg
        authorName
        createdAt
        commentsCount
        user {
          pseudo
          avatarUrl
        }
      }
      cursor
    }
    pageInfo {
      hasNextPage
      endCursor
    }
  }
}

# Réponse:
{
  "data": {
    "quotesFeedRelay": {
      "edges": [
        {
          "node": { "id": "...", "msg": "Citation 1" },
          "cursor": "Q2l0YXRpb246MjAyNi0wMS0yOFQxMjozNDo1Ni4xMjM0NTY="
        },
        // ... 9 autres citations
      ],
      "pageInfo": {
        "hasNextPage": true,
        "endCursor": "Q2l0YXRpb246MjAyNi0wMS0yOFQwOToxNTozMi43ODkwMTI="
      }
    }
  }
}

# Requête suivante (scroll): utiliser endCursor comme after
query {
  quotesFeedRelay(first: 10, after: "Q2l0YXRpb246MjAyNi0wMS0yOFQwOToxNTozMi43ODkwMTI=") {
    edges {
      node {
        id
        msg
      }
      cursor
    }
    pageInfo {
      hasNextPage
      endCursor
    }
  }
}

# Continuer jusqu'à ce que hasNextPage = false
```

**Intégration avec Apollo Client** (React Native):

```typescript
import { gql, useQuery } from '@apollo/client';

const QUOTES_FEED_RELAY = gql`
  query QuotesFeedRelay($first: Int!, $after: String) {
    quotesFeedRelay(first: $first, after: $after) {
      edges {
        node {
          id
          msg
          authorName
        }
        cursor
      }
      pageInfo {
        hasNextPage
        endCursor
      }
    }
  }
`;

function QuotesFeed() {
  const { data, loading, fetchMore } = useQuery(QUOTES_FEED_RELAY, {
    variables: { first: 20 },
  });

  const loadMore = () => {
    fetchMore({
      variables: {
        after: data.quotesFeedRelay.pageInfo.endCursor,
      },
    });
  };

  // Render avec FlatList + onEndReached={loadMore}
}
```

---

## 🛠️ Troubleshooting

### Erreur: "Authentication required"

→ Vérifier que le header `Authorization: Bearer <token>` est présent.

### Erreur: "Email already registered"

→ L'email est déjà utilisé. Utiliser la mutation `login` à la place.

### Erreur: "Citation not found"

→ Vérifier que le `citation_id` existe dans la base de données.

### Base de données vide au démarrage

→ Les tables sont créées automatiquement au startup (`init_db()`).

---

## 📦 Dépendances Principales

```
fastapi==0.109.0
strawberry-graphql[fastapi]==0.219.0
sqlalchemy==2.0.25
psycopg2-binary==2.9.9
pyjwt==2.8.0
bcrypt==4.1.2
uvicorn[standard]==0.27.0
```

---

## 👨‍💻 Développement

### Ajouter une nouvelle Query

1. Définir le type GraphQL dans `src/schemas/`
2. Ajouter la query dans `src/resolvers/query.py`
3. Utiliser `async def` et le context middleware

```python
@strawberry.field
async def my_query(self, info: Info, arg: str) -> MyType:
    context: GraphQLContext = info.context
    db = context.db
    # ...
```

### Ajouter une nouvelle Mutation

1. Définir l'input et le type de retour dans `src/schemas/`
2. Ajouter la mutation dans `src/resolvers/mutation.py`
3. Utiliser `async def` et `require_auth()` si authentification nécessaire

```python
@strawberry.mutation
async def my_mutation(self, info: Info, input: MyInput) -> MyType:
    context: GraphQLContext = info.context
    user = require_auth(context)  # Si auth requise
    db = context.db
    # ...
```

---

## 📄 Licence

Propriétaire - Quoday

---

## 🚀 Prochaines Étapes

- [x] ~~Ajouter des mutations de mise à jour/suppression (updateCitation, deleteCitation, etc.)~~ ✅ **Terminé !**
- [x] ~~Implémenter la pagination Relay-style (cursors)~~ ✅ **Terminé !**
- [ ] Implémenter les subscriptions GraphQL (WebSocket) pour les notifications en temps réel
- [ ] Ajouter des tests unitaires et d'intégration
- [ ] Intégrer une API externe pour récupérer des citations réelles
- [ ] Ajouter un système de permissions (admin, user, etc.)

---

**Fait avec ❤️ pour Quoday**
