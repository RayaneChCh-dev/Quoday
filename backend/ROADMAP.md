# Quoday Backend - Roadmap Sprint Final

**Projet d'1 semaine - Sprint final (2-3 jours restants)**

---

## ✅ Terminé (Jours 1-4)

### Backend Core ✅
- [x] FastAPI + Strawberry GraphQL configuré
- [x] Models SQLAlchemy (User, Citation, Comment, Subscription)
- [x] Authentification JWT (register, login)
- [x] CRUD Citations (utilisateur + réelles)
- [x] CRUD Commentaires
- [x] Citation du jour (setDailyCitation)
- [x] Pagination Relay (scroll infini)
- [x] Middleware GraphQL auth
- [x] NeonDB PostgreSQL
- [x] Docker setup

### Documentation ✅
- [x] README complet
- [x] Guide GraphQL Playground
- [x] Exemples pagination Relay

---

## 🔥 Jour 5 (Aujourd'hui) - Priorité Absolue

### 1. Tests Critiques (2-3h)
- [ ] Test register → login flow
- [ ] Test création citation + commentaires
- [ ] Test pagination Relay
- [ ] Test authentification JWT
- [ ] **But**: S'assurer que le core fonctionne

### 2. Features Manquantes Essentielles (3-4h)
- [ ] **deleteCitation** (auteur uniquement)
- [ ] **updateCitation** (auteur uniquement)
- [ ] **deleteComment** (auteur uniquement)
- [ ] Validation basique inputs (longueur msg, email format)

**Code à ajouter:**
```graphql
mutation {
  deleteCitation(citationId: UUID!): Boolean
  updateCitation(citationId: UUID!, msg: String!): CitationType
  deleteComment(commentId: UUID!): Boolean
}
```

### 3. Abonnement Simplifié (1h)
- [ ] Endpoint `mySubscription` (retourne free/premium)
- [ ] **PAS de paiement** (Stripe retiré)
- [ ] Admin peut changer plan manuellement en DB
- [ ] Badge "Premium" dans UserType

**Note**: Le système d'abonnement est symbolique. Pas de billing, pas de limites réelles.

---

## 🎯 Jour 6 - Finalisation

### 1. Amélioration IA Reformulation (2-3h)
**Option A** (si pas de budget API):
- [ ] Améliorer le mock avec plus de variété
- [ ] Ajouter plus de tons (10 tons)
- [ ] Historique des reformulations

**Option B** (si budget API):
- [ ] Intégrer OpenAI API (GPT-3.5-turbo, cheap)
- [ ] Limiter à 5 reformulations/jour (sans vérification)
- [ ] Fallback sur mock si erreur

### 2. Feed Amélioré (1-2h)
- [ ] Filtrer par auteur (userCitations query)
- [ ] Trier par popularité (nombre de commentaires)
- [ ] Query `searchCitations(keyword: String)`

### 3. Polish Final (1h)
- [ ] Messages d'erreur clairs (français)
- [ ] Validation tous les inputs
- [ ] CORS configuré pour production

---

## 📦 Jour 7 - Déploiement & Documentation

### 1. Déploiement (2-3h)
- [ ] Déployer sur Railway/Render
- [ ] Configurer NeonDB production
- [ ] Variables d'environnement production
- [ ] Tester l'API en production

### 2. Documentation Finale (1-2h)
- [ ] Guide de déploiement
- [ ] Variables d'env expliquées
- [ ] Guide de test pour le jury
- [ ] Exemples de requêtes pour démo

### 3. Préparation Démo (1h)
- [ ] Script de seed avec données de démo
- [ ] Collection Postman/Insomnia exportée
- [ ] Screenshots GraphQL Playground
- [ ] Vidéo courte de démo (optionnel)

---

## ❌ Retiré du Scope (Pas le temps)

- ❌ **Système de paiement Stripe** (trop complexe)
- ❌ **Notifications push** (pas essentiel)
- ❌ **Analytics dashboard** (nice-to-have)
- ❌ **2FA / OAuth** (overkill)
- ❌ **Système de modération** (pas le temps)
- ❌ **Threads de commentaires** (trop complexe)
- ❌ **Redis caching** (optimisation prématurée)
- ❌ **Rate limiting** (pas critique pour démo)

---

## 🎯 MVP Final (Ce qui doit marcher)

### Features Core
✅ Authentification (register, login, JWT)
✅ Citations utilisateurs
✅ Citations réelles (personnalités)
✅ Citation du jour
✅ Commentaires
✅ Pagination Relay (scroll infini)
🔄 CRUD complet (update, delete)
🔄 Reformulation IA (mock amélioré ou API)
🔄 Abonnement symbolique (free/premium)

### Features Nice-to-Have (si temps)
- Recherche de citations
- Filtres (par auteur, popularité)
- Validation stricte des inputs

---

## 📊 Planning Réaliste

| Jour | Tâches | Temps |
|------|--------|-------|
| **J5** | Tests + CRUD manquant + Abonnement | 6-7h |
| **J6** | IA + Feed amélioré + Polish | 4-5h |
| **J7** | Déploiement + Documentation + Démo | 4-5h |

**Total**: ~15h sur 3 jours = **Réalisable**

---

## 🚀 Résultat Attendu

À la fin du sprint :
- ✅ Backend GraphQL **100% fonctionnel**
- ✅ Déployé en production
- ✅ Documentation complète
- ✅ Données de démo chargées
- ✅ Prêt pour la présentation

**Focus**: Livrer un MVP propre et fonctionnel, pas un produit complet avec toutes les features.

---

## 📝 Notes

- **Priorité #1**: Ce qui existe doit **fonctionner parfaitement**
- **Priorité #2**: Finir le CRUD complet
- **Priorité #3**: Polish + démo
- **Budget API**: Si pas de budget OpenAI, garder le mock (c'est OK pour une démo)
- **Abonnements**: Symbolique uniquement, pas de vraie limitation ni paiement

---

**Version**: 2.1 (Sprint Final)
**Date**: 2026-01-28
**Durée restante**: 2-3 jours
**Objectif**: MVP déployé et présentable
