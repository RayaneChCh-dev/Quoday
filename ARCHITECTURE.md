# Quoday Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         MOBILE APP (Expo)                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   Welcome    │  │  Onboarding  │  │     Home     │         │
│  │   Screen     │→ │    Flow      │→ │    Screen    │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
│         │                                     │                  │
│         │                                     ↓                  │
│         │          ┌──────────────────────────────┐             │
│         │          │    Tab Navigation           │             │
│         │          │  • Home                     │             │
│         │          │  • Favorites                │             │
│         │          │  • Profile                  │             │
│         │          └──────────────────────────────┘             │
│         │                                                        │
│         ↓                                                        │
│  ┌─────────────────────────────────────────────────┐           │
│  │         Services Layer                           │           │
│  │  • Auth Service (Google OAuth)                  │           │
│  │  • API Service (Axios + JWT)                    │           │
│  │  • Notification Service (Expo Push)             │           │
│  └─────────────────────────────────────────────────┘           │
│                          │                                       │
└──────────────────────────┼───────────────────────────────────────┘
                           │
                           │ HTTPS/REST
                           │
┌──────────────────────────┼───────────────────────────────────────┐
│                          ↓                                        │
│                   EXPRESS SERVER                                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐       │
│  │  Auth Routes │   │  User Routes │   │ Quote Routes │       │
│  │  /auth/*     │   │  /user/*     │   │ /quotes/*    │       │
│  └──────────────┘   └──────────────┘   └──────────────┘       │
│                                                                  │
│  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐       │
│  │   Favorites  │   │     Auth     │   │    Cron      │       │
│  │    Routes    │   │  Middleware  │   │   Service    │       │
│  │ /favorites/* │   │    (JWT)     │   │  (Daily Job) │       │
│  └──────────────┘   └──────────────┘   └──────────────┘       │
│                                                                  │
│  ┌──────────────────────────────────────────────────────┐      │
│  │              Services Layer                           │      │
│  │  • Quote Service (API Ninjas integration)            │      │
│  │  • Notification Service (Expo Server SDK)            │      │
│  │  • Cron Service (Daily quote scheduler)              │      │
│  └──────────────────────────────────────────────────────┘      │
│                          │                                       │
└──────────────────────────┼───────────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ↓                  ↓                  ↓
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   MongoDB    │  │  API Ninjas  │  │    Expo      │
│    Atlas     │  │   Quotes API │  │  Push API    │
│   (Prisma)   │  │              │  │              │
└──────────────┘  └──────────────┘  └──────────────┘
```

## Data Flow

### 1. User Authentication Flow

```
User Opens App
     ↓
Check Auth Token (SecureStore)
     ↓
┌────────────────┐
│  Authenticated? │
└────────────────┘
     ↓         ↓
   YES        NO
     ↓         ↓
 Home       Welcome Screen
Screen           ↓
           Google Sign-In
                 ↓
           Backend Verifies Token
                 ↓
           Create/Find User in DB
                 ↓
           Return JWT Token
                 ↓
           Store Token (SecureStore)
                 ↓
           Onboarding (if new user)
                 ↓
           Home Screen
```

### 2. Daily Quote Delivery Flow

```
Cron Job (00:05 UTC Daily)
     ↓
Fetch All Users (notificationsOn = true)
     ↓
For Each User:
     ↓
┌─────────────────────────┐
│ User Has Preferences?   │
└─────────────────────────┘
     ↓         ↓
   YES        NO
     ↓         ↓
Pick Random  Use Quote
Category     of the Day
from Prefs      API
     ↓         ↓
API Ninjas   (v2/quoteoftheday)
v1/quotes?
category=X
     ↓
└─────┴──────┘
     ↓
Save Quote to User Record
(lastQuoteDate, lastQuoteText, etc.)
     ↓
Send Push Notification
(Expo Server SDK)
     ↓
User Receives Notification
```

### 3. Quote Retrieval Flow (App)

```
User Opens App / Pulls to Refresh
     ↓
GET /quotes/today
     ↓
┌──────────────────────────┐
│ User has quote for       │
│ today (lastQuoteDate)?   │
└──────────────────────────┘
     ↓         ↓
   YES        NO
     ↓         ↓
Return      Generate New
Cached      Quote from
Quote       API Ninjas
     ↓         ↓
     └────┬────┘
          ↓
    Display Quote
          ↓
    User Actions:
    • Add to Favorites
    • Share Quote
```

## Database Schema

### User Collection
```javascript
{
  id: ObjectId,
  googleId: String (unique),
  email: String (unique),
  firstName: String,
  lastName: String,
  preferences: [String],  // ['inspirational', 'motivational', ...]
  expoPushToken: String,
  notificationTime: String,  // '08:00'
  notificationsOn: Boolean,
  lastQuoteDate: String,     // 'YYYY-MM-DD'
  lastQuoteText: String,
  lastQuoteAuthor: String,
  lastQuoteCategory: String,
  createdAt: DateTime,
  updatedAt: DateTime
}
```

### Favorite Collection
```javascript
{
  id: ObjectId,
  userId: ObjectId (ref: User),
  quoteText: String,
  author: String,
  category: String,
  savedAt: DateTime
}
```

## API Endpoints Summary

### Public Endpoints
- `POST /auth/google` - Google OAuth sign-in

### Protected Endpoints (JWT Required)
- `GET /user/profile` - Get user profile
- `PATCH /user/profile` - Update profile
- `PATCH /user/preferences` - Update quote preferences
- `PATCH /user/notifications` - Update notification settings
- `GET /quotes/today` - Get today's quote
- `GET /quotes/categories` - Get available categories
- `GET /favorites` - List user favorites
- `POST /favorites` - Add favorite
- `DELETE /favorites/:id` - Remove favorite

### Admin Endpoints
- `POST /admin/trigger-daily-quote` - Manual trigger (testing)

## External API Integration

### API Ninjas Quotes API

**Base URL**: `https://api.api-ninjas.com`

**Authentication**: Header `X-Api-Key: YOUR_KEY`

**Endpoints Used**:
1. `GET /v1/quotes?category={cat}&limit=1`
   - Returns random quote in category
   - Used for personalized quotes

2. `GET /v2/quoteoftheday`
   - Returns same quote for everyone (changes daily)
   - Used as fallback

**Rate Limits**: 10,000 requests/month (free tier)

## Security Measures

1. **Authentication**
   - Google OAuth 2.0 for user authentication
   - JWT tokens with 30-day expiration
   - Secure token storage (SecureStore on mobile)

2. **Authorization**
   - JWT middleware protects all user endpoints
   - User can only access own data (userId from JWT)
   - Favorite ownership verification on delete

3. **Environment Variables**
   - Sensitive keys stored in .env files
   - Not committed to version control
   - Different configs for dev/prod

4. **API Security**
   - CORS enabled for frontend origin
   - Input validation on all endpoints
   - Error messages don't expose internals

## Notification Architecture

### Push Notification Flow

```
Backend Cron Job
     ↓
Generate Quote
     ↓
Build Notification Payload:
{
  to: user.expoPushToken,
  title: "✨ Your Daily Quote",
  body: "Quote text - Author",
  data: { quote, author, category }
}
     ↓
Send via Expo Server SDK
     ↓
Expo Push Service
     ↓
Apple APNs / Google FCM
     ↓
User Device Receives Notification
```

### Notification Permissions

1. **Request**: During onboarding flow
2. **Check**: Before sending push tokens to backend
3. **Update**: User can toggle in Profile settings

## Scalability Considerations

### Current MVP Approach
- Single server instance
- Cron job runs on server
- Sequential notification sending

### Future Improvements
1. **Queue System** (Bull/Redis)
   - Async notification processing
   - Retry failed sends
   - Handle rate limits

2. **Scheduled Notifications**
   - Honor user's local timezone
   - Smart delivery time

3. **Caching**
   - Redis for quote caching
   - Reduce API Ninjas calls

4. **Database Optimization**
   - Indexes on frequently queried fields
   - Connection pooling

5. **Monitoring**
   - Error tracking (Sentry)
   - Analytics (Mixpanel)
   - Performance monitoring

## Development Workflow

```
Developer
     ↓
┌─────────────────┐
│  Edit Code      │
└─────────────────┘
     ↓
┌─────────────────┐
│  Backend        │  npm run dev (nodemon auto-restart)
│  Frontend       │  npx expo start (hot reload)
└─────────────────┘
     ↓
Test on Device/Emulator
     ↓
Commit to Git
     ↓
Deploy (EAS Build for mobile, Railway/Heroku for backend)
```

## Tech Stack Rationale

### Why Expo?
- Fast development with hot reload
- Built-in modules (auth, notifications, sharing)
- Easy deployment with EAS Build
- Cross-platform (iOS/Android) from one codebase

### Why Prisma + MongoDB?
- Type-safe database access
- Simple schema definition
- MongoDB Atlas free tier
- NoSQL flexibility for MVP

### Why API Ninjas?
- Free tier sufficient (10k/month)
- High-quality quotes
- Multiple categories
- Quote of the Day endpoint

### Why Node.js/Express?
- JavaScript full-stack
- Large ecosystem
- Easy to deploy
- Great for REST APIs

## Testing Strategy

### Manual Testing
- Test each screen flow
- Verify API responses
- Check notification delivery

### Automated Testing (Future)
- Unit tests (Jest)
- API tests (Supertest)
- E2E tests (Detox)

## Deployment Checklist

### Backend
- [ ] Set production environment variables
- [ ] Run Prisma migrations
- [ ] Configure CORS for production domain
- [ ] Set up monitoring/logging
- [ ] Configure automatic restarts

### Frontend
- [ ] Update app.json with production settings
- [ ] Configure EAS project
- [ ] Build production APK/IPA
- [ ] Submit to stores (Google Play/App Store)
- [ ] Set up crash reporting

---

This architecture is designed for MVP speed while maintaining code quality and scalability for future growth.
