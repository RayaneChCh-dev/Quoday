# Quoday Backend v2.0 - Roadmap

Roadmap de développement pour le backend Quoday après la migration v2.0.

---

## ✅ Phase 0: Migration v2.0 (TERMINÉ)

**Status**: ✅ COMPLÉTÉ
**Date**: 2026-01-27

### Changements Majeurs

**Base de Données:**
- [x] Renommé `quotes` → `citations`
- [x] Renommé `username` → `pseudo` dans users
- [x] Renommé `content` → `msg` dans citations
- [x] Ajouté `author_name` et `author_avatar_url` dans citations
- [x] Rendu `citations.user_id` nullable (pour citations réelles)
- [x] Créé table `subscriptions` (free/premium)
- [x] Supprimé table `likes` (feature retirée)
- [x] Renommé `quote_id` → `citation_id` dans comments

**Modèles SQLAlchemy:**
- [x] User (avec pseudo)
- [x] Citation (avec author_name/avatar)
- [x] Comment (avec citation_id)
- [x] Subscription (nouveau)
- [x] AIReformulation (inchangé)

**Schemas GraphQL:**
- [x] UserType (avec pseudo)
- [x] CitationType (avec author_name, author_avatar_url)
- [x] CommentType (avec citation_id)
- [x] SubscriptionType (nouveau)
- [x] AIReformulationType (inchangé)

**Resolvers:**
- [x] Query: `dailyQuote`
- [x] Query: `quotesFeed` (nouveau nom)
- [x] Query: `user`
- [x] Query: `comments`
- [x] Query: `me`
- [x] Mutation: `register`
- [x] Mutation: `login`
- [x] Mutation: `createCitation` (supporte citations réelles)
- [x] Mutation: `commentCitation`
- [x] Mutation: `setDailyCitation` (nouveau)
- [x] Mutation: `reformulateCitation`

**Scripts:**
- [x] Script de migration (`migrate_db.py`)
- [x] Script de seed (`seed_db.py`)

**Documentation:**
- [x] Guide Postman complet (`POSTMAN_GUIDE.md`)
- [x] README mis à jour
- [x] Roadmap mis à jour

**Deliverables:**
- Backend v2.0 opérationnel
- Tous les endpoints GraphQL fonctionnels
- Base de données migrée
- Documentation complète

---

## 🔄 Phase 1: Tests & Validation

**Durée estimée**: 2-3 jours
**Status**: 📋 À FAIRE

### Objectifs

Valider complètement le nouveau schéma et l'API.

### Tâches

**Tests Unitaires:**
- [ ] Tests des modèles SQLAlchemy
  - [ ] User model (pseudo unique, email unique)
  - [ ] Citation model (user_id nullable)
  - [ ] Comment model
  - [ ] Subscription model
  - [ ] AIReformulation model

**Tests d'Intégration:**
- [ ] Test du flow complet d'authentification
  - [ ] Register → auto-création subscription free
  - [ ] Login → génération JWT
  - [ ] Me → récupération user authentifié

- [ ] Test des citations utilisateurs
  - [ ] Create citation (avec auth)
  - [ ] Get quotes feed
  - [ ] Get daily quote

- [ ] Test des citations réelles
  - [ ] Create citation (avec author_name)
  - [ ] Set daily citation
  - [ ] Vérifier user_id NULL

- [ ] Test des commentaires
  - [ ] Create comment (avec auth)
  - [ ] Get comments
  - [ ] Vérifier citation_id

- [ ] Test de la reformulation IA
  - [ ] Reformulate avec différents tones
  - [ ] Vérifier sauvegarde historique

**Tests de Sécurité:**
- [ ] Vérifier que endpoints protégés rejettent les requêtes non-auth
- [ ] Tester expiration JWT
- [ ] Tester validation des inputs
- [ ] Tester protection contre injection SQL

**Tests de Performance:**
- [ ] Charger 1000 citations et mesurer temps de réponse
- [ ] Tester pagination du feed
- [ ] Optimiser requêtes N+1

### Outils
- pytest
- pytest-asyncio
- Factory Boy (pour fixtures)

### Checklist
- [ ] Couverture de code > 80%
- [ ] Tous les tests passent
- [ ] Pas de régressions
- [ ] Performance acceptable (<200ms pour queries simples)

---

## 🎨 Phase 2: Amélioration des Citations

**Durée estimée**: 3-4 jours
**Status**: 📋 À FAIRE

### Objectifs

Améliorer la gestion et l'affichage des citations.

### Tâches

**Validation:**
- [ ] Validation longueur du `msg` (min 10, max 500 caractères)
- [ ] Validation format email
- [ ] Validation format pseudo (alphanumeric + underscore)
- [ ] Empêcher contenu offensant (filtrage basique)

**Recherche:**
- [ ] Ajouter Query `searchCitations(keyword: String)`
- [ ] Recherche full-text sur `msg`
- [ ] Recherche par `author_name`
- [ ] Recherche par `user.pseudo`

**Filtres:**
- [ ] Filtrer citations par utilisateur (`userCitations`)
- [ ] Filtrer citations réelles uniquement
- [ ] Filtrer citations utilisateurs uniquement
- [ ] Tri par date / popularité (nombre de commentaires)

**Édition:**
- [ ] Mutation `updateCitation` (auteur uniquement)
- [ ] Mutation `deleteCitation` (auteur uniquement)
- [ ] Historique des modifications (audit trail)

**Daily Quote Avancé:**
- [ ] Planification de daily quotes à l'avance
- [ ] Rotation automatique quotidienne
- [ ] Notification push pour la citation du jour

### Checklist
- [ ] Validation des inputs fonctionnelle
- [ ] Recherche rapide et pertinente
- [ ] Édition/suppression sécurisées
- [ ] System de daily quote automatisé

---

## 💬 Phase 3: Amélioration des Commentaires

**Durée estimée**: 2-3 jours
**Status**: 📋 À FAIRE

### Objectifs

Enrichir le système de commentaires.

### Tâches

**CRUD Complet:**
- [ ] Mutation `updateComment` (auteur uniquement)
- [ ] Mutation `deleteComment` (auteur uniquement)
- [ ] Soft delete (marqué comme supprimé au lieu de vraiment supprimer)

**Pagination:**
- [ ] Paginer les commentaires (limit, offset)
- [ ] Tri par date (newest/oldest)
- [ ] Afficher total de commentaires

**Modération:**
- [ ] Report comment (signalement)
- [ ] Admin peut masquer/supprimer commentaires
- [ ] Filtrage automatique de contenu offensant

**Interactions:**
- [ ] Répondre à un commentaire (threads)
- [ ] Mentionner un utilisateur (@pseudo)
- [ ] Notifications de mentions

### Checklist
- [ ] CRUD commentaires complet
- [ ] Pagination fonctionnelle
- [ ] Système de modération en place
- [ ] Threads de commentaires (optionnel)

---

## 🤖 Phase 4: Intégration IA Réelle

**Durée estimée**: 3-5 jours
**Status**: 📋 À FAIRE

### Objectifs

Remplacer le mock IA par une vraie intégration AI.

### Tâches

**Choix de l'API:**
- [ ] Évaluer OpenAI GPT-4
- [ ] Évaluer Anthropic Claude
- [ ] Évaluer alternatives (Mistral, etc.)
- [ ] Choisir en fonction du budget et qualité

**Intégration:**
- [ ] Créer service `AIService`
- [ ] Intégrer l'API choisie
- [ ] Gérer les erreurs et timeouts
- [ ] Implémenter retry logic

**Prompts:**
- [ ] Créer prompts pour chaque tone:
  - Humoristique
  - Sarcastique
  - Sérieux
  - Poétique
  - Calme
  - Inspirant
  - Philosophique

**Gestion des Quotas:**
- [ ] Limiter reformulations pour users free (5/jour)
- [ ] Illimité pour users premium
- [ ] Cache des reformulations identiques
- [ ] Tracking de l'usage

**Sécurité:**
- [ ] Validation de l'input avant envoi à l'IA
- [ ] Filtrage de l'output IA
- [ ] Rate limiting par utilisateur
- [ ] Logs des appels IA

### Checklist
- [ ] IA intégrée et fonctionnelle
- [ ] Qualité des reformulations validée
- [ ] Quotas implémentés
- [ ] Coûts maîtrisés

---

## 💳 Phase 5: Système d'Abonnements

**Durée estimée**: 4-5 jours
**Status**: 📋 À FAIRE

### Objectifs

Implémenter le système premium/free.

### Tâches

**Gestion des Plans:**
- [ ] Mutation `upgradeToPremium`
- [ ] Mutation `cancelSubscription`
- [ ] Query `mySubscription`
- [ ] Vérification expiration abonnement

**Limites Free:**
- [ ] Limiter citations créées (10/jour)
- [ ] Limiter reformulations IA (5/jour)
- [ ] Pas de publicités (flag)

**Avantages Premium:**
- [ ] Citations illimitées
- [ ] Reformulations IA illimitées
- [ ] Tones exclusifs
- [ ] Badge premium sur profil
- [ ] Statistiques avancées

**Paiement:**
- [ ] Intégration Stripe
- [ ] Webhooks Stripe
- [ ] Gestion des renouvellements
- [ ] Gestion des échecs de paiement

**Admin:**
- [ ] Dashboard admin pour voir abonnements
- [ ] Accorder premium manuellement
- [ ] Statistiques de conversion

### Checklist
- [ ] Plans free/premium fonctionnels
- [ ] Limites appliquées correctement
- [ ] Paiement Stripe intégré
- [ ] Dashboard admin opérationnel

---

## 📊 Phase 6: Analytics & Statistiques

**Durée estimée**: 2-3 jours
**Status**: 📋 À FAIRE

### Objectifs

Ajouter des statistiques pour les utilisateurs et admins.

### Tâches

**Statistiques Utilisateur:**
- [ ] Query `myStats`
  - Total citations créées
  - Total commentaires reçus
  - Citations les plus commentées
  - Reformulations utilisées

**Statistiques Globales:**
- [ ] Total utilisateurs
- [ ] Total citations
- [ ] Citations du jour vues
- [ ] Utilisateurs actifs

**Tracking:**
- [ ] Vues de citations
- [ ] Clics sur profils
- [ ] Utilisation de l'IA
- [ ] Taux de conversion premium

**Dashboard Admin:**
- [ ] Vue d'ensemble de la plateforme
- [ ] Graphiques de croissance
- [ ] Utilisateurs les plus actifs
- [ ] Revenus

### Checklist
- [ ] Stats utilisateur disponibles
- [ ] Dashboard admin fonctionnel
- [ ] Tracking précis
- [ ] Graphiques clairs

---

## 🔔 Phase 7: Notifications

**Durée estimée**: 3-4 jours
**Status**: 📋 À FAIRE

### Objectifs

Système de notifications en temps réel.

### Tâches

**Types de Notifications:**
- [ ] Nouveau commentaire sur ma citation
- [ ] Mention dans un commentaire
- [ ] Citation du jour disponible
- [ ] Abonnement expiré
- [ ] Reformulation terminée (si async)

**Implémentation:**
- [ ] Table `notifications`
- [ ] Query `myNotifications`
- [ ] Mutation `markNotificationAsRead`
- [ ] WebSocket pour temps réel (optionnel)

**Push Notifications:**
- [ ] Intégration Expo push (mobile)
- [ ] Intégration Firebase (web)
- [ ] Gestion des tokens push
- [ ] Préférences de notifications

### Checklist
- [ ] Notifications en base de données
- [ ] Lecture/marquage fonctionnel
- [ ] Push notifications intégrées
- [ ] Préférences utilisateur respectées

---

## 🚀 Phase 8: Optimisation & Scaling

**Durée estimée**: 3-5 jours
**Status**: 📋 À FAIRE

### Objectifs

Optimiser les performances pour le scaling.

### Tâches

**Caching:**
- [ ] Redis pour caching
- [ ] Cache daily quote (24h)
- [ ] Cache quotes feed (5min)
- [ ] Cache user profiles (1h)

**Database:**
- [ ] Ajouter indexes sur colonnes fréquentes
- [ ] Optimiser requêtes N+1
- [ ] Connection pooling
- [ ] Read replicas (si nécessaire)

**API:**
- [ ] Rate limiting global
- [ ] Rate limiting par utilisateur
- [ ] Query complexity limiting (GraphQL)
- [ ] Pagination obligatoire sur feed

**Monitoring:**
- [ ] Intégration Sentry (error tracking)
- [ ] Logs structurés
- [ ] Métriques de performance
- [ ] Alertes

**CDN:**
- [ ] CDN pour avatars
- [ ] Optimisation images
- [ ] Lazy loading

### Checklist
- [ ] Redis opérationnel
- [ ] Indexes en place
- [ ] Rate limiting actif
- [ ] Monitoring complet
- [ ] Performance <100ms (queries simples)

---

## 🛡️ Phase 9: Sécurité Avancée

**Durée estimée**: 2-3 jours
**Status**: 📋 À FAIRE

### Objectifs

Renforcer la sécurité de la plateforme.

### Tâches

**Authentification:**
- [ ] 2FA (two-factor authentication)
- [ ] OAuth Google/Facebook
- [ ] Reset password par email
- [ ] Email verification

**Autorisation:**
- [ ] Rôles (user, admin, moderator)
- [ ] Permissions granulaires
- [ ] Audit log des actions sensibles

**Protection:**
- [ ] CSRF protection
- [ ] XSS prevention
- [ ] SQL injection tests
- [ ] Brute force protection
- [ ] DDoS protection (Cloudflare)

**Confidentialité:**
- [ ] RGPD compliance
- [ ] Export données utilisateur
- [ ] Suppression compte
- [ ] Politique de confidentialité

### Checklist
- [ ] 2FA fonctionnel
- [ ] Rôles et permissions en place
- [ ] Protection contre attaques communes
- [ ] RGPD compliant

---

## 📈 Résumé des Phases

| Phase | Status | Durée | Priorité |
|-------|--------|-------|----------|
| 0: Migration v2.0 | ✅ Terminé | - | Critique |
| 1: Tests & Validation | 📋 À faire | 2-3j | Haute |
| 2: Amélioration Citations | 📋 À faire | 3-4j | Haute |
| 3: Amélioration Commentaires | 📋 À faire | 2-3j | Moyenne |
| 4: Intégration IA | 📋 À faire | 3-5j | Haute |
| 5: Abonnements | 📋 À faire | 4-5j | Haute |
| 6: Analytics | 📋 À faire | 2-3j | Moyenne |
| 7: Notifications | 📋 À faire | 3-4j | Moyenne |
| 8: Optimisation | 📋 À faire | 3-5j | Moyenne |
| 9: Sécurité | 📋 À faire | 2-3j | Haute |

**Total estimé**: 24-35 jours de développement

---

## 🎯 Priorités Immédiates

### Semaine 1-2
1. ✅ Phase 0: Migration (FAIT)
2. 🔄 Phase 1: Tests & Validation
3. 🔄 Phase 2: Amélioration Citations

### Semaine 3-4
4. Phase 4: Intégration IA réelle
5. Phase 5: Système d'abonnements (MVP)

### Semaine 5-6
6. Phase 3: Commentaires avancés
7. Phase 6: Analytics basiques
8. Phase 7: Notifications essentielles

### Semaine 7+
9. Phase 8: Optimisation
10. Phase 9: Sécurité avancée

---

## 📝 Notes

- **Features supprimées**: Likes (simplifie l'app)
- **Nouveau modèle**: Citations réelles (personnalités) vs citations utilisateurs
- **Focus**: Qualité du contenu et interaction via commentaires
- **Monétisation**: Premium pour IA illimité et fonctionnalités avancées

---

**Dernière mise à jour**: 2026-01-27
**Version**: 2.0.0
**Maintainer**: Quoday Development Team
