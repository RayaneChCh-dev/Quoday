# Quoday - Complete File Index

## 📚 Documentation Files (Start Here!)

| File | Purpose | When to Use |
|------|---------|-------------|
| **QUICKSTART.md** | 10-minute rapid setup guide | First time setup |
| **README.md** | Complete setup, deployment & troubleshooting | Detailed reference |
| **QUICK_REFERENCE.md** | Commands, API, troubleshooting cheat sheet | Daily development |
| **FILE_TREE.txt** | Visual project structure | Understanding codebase |
| **ARCHITECTURE.md** | System design, data flow, diagrams | Understanding how it works |
| **FEATURES.md** | Complete feature checklist & roadmap | Feature reference |
| **PROJECT_SUMMARY.md** | Project overview & statistics | High-level understanding |
| **INDEX.md** | This file - complete file listing | Finding files |

## 🔧 Root Configuration

| File | Purpose |
|------|---------|
| **package.json** | Root scripts (install-all, dev, backend, frontend) |
| **.gitignore** | Git ignore patterns for the entire project |

## 🖥️  Backend Files

### Configuration
| File | Purpose |
|------|---------|
| **backend/package.json** | Backend dependencies & scripts |
| **backend/.env.example** | Environment variable template |
| **backend/.gitignore** | Backend-specific ignores |

### Database
| File | Purpose |
|------|---------|
| **backend/prisma/schema.prisma** | Prisma schema (User & Favorite models) |

### Core Server
| File | Purpose |
|------|---------|
| **backend/src/server.js** | Main Express server with routes, middleware, cron |

### Middleware
| File | Purpose |
|------|---------|
| **backend/src/middleware/auth.js** | JWT authentication middleware |

### Routes (API Endpoints)
| File | Endpoints | Purpose |
|------|-----------|---------|
| **backend/src/routes/auth.js** | POST /auth/google | Google OAuth authentication |
| **backend/src/routes/user.js** | GET/PATCH /user/* | User profile & settings |
| **backend/src/routes/quotes.js** | GET /quotes/* | Today's quote & categories |
| **backend/src/routes/favorites.js** | GET/POST/DELETE /favorites/* | Favorites CRUD |

### Services
| File | Purpose |
|------|---------|
| **backend/src/services/quoteService.js** | API Ninjas integration, quote generation |
| **backend/src/services/notificationService.js** | Expo push notification sending |
| **backend/src/services/cronService.js** | Daily quote scheduler (00:05 UTC) |

### Utils
| File | Purpose |
|------|---------|
| **backend/src/utils/prisma.js** | Prisma client singleton |

## 📱 Frontend Files

### Configuration
| File | Purpose |
|------|---------|
| **frontend/package.json** | Frontend dependencies & scripts |
| **frontend/app.json** | Expo configuration (app name, splash, icons) |
| **frontend/.env.example** | Environment variable template |
| **frontend/.gitignore** | Frontend-specific ignores |

### Navigation
| File | Purpose |
|------|---------|
| **frontend/app/_layout.tsx** | Root layout wrapper (SafeAreaProvider, Stack) |

### Auth Screens
| File | Purpose |
|------|---------|
| **frontend/app/index.tsx** | Splash screen (auth check & redirect) |
| **frontend/app/welcome.tsx** | Welcome screen with Google Sign-In |
| **frontend/app/onboarding.tsx** | 2-step onboarding (name + preferences) |

### Tab Navigation
| File | Purpose |
|------|---------|
| **frontend/app/(tabs)/_layout.tsx** | Tab navigator (3 tabs) |
| **frontend/app/(tabs)/home.tsx** | Home screen (daily quote display) |
| **frontend/app/(tabs)/favorites.tsx** | Favorites list screen |
| **frontend/app/(tabs)/profile.tsx** | Profile & settings screen |

### Services
| File | Purpose |
|------|---------|
| **frontend/services/api.ts** | Axios API client with JWT interceptors |
| **frontend/services/auth.ts** | Google OAuth & token management |
| **frontend/services/notifications.ts** | Push notification registration |

### Constants
| File | Purpose |
|------|---------|
| **frontend/constants/index.ts** | Colors, categories, config values |

## 📊 File Statistics

```
Total Files: 32
├── Documentation: 8 files
├── Configuration: 6 files
├── Backend Code: 12 files
└── Frontend Code: 13 files

Code Files by Type:
├── JavaScript (.js): 9 files
├── TypeScript (.ts): 3 files
├── TypeScript React (.tsx): 8 files
├── Prisma (.prisma): 1 file
└── JSON (.json): 5 files

Lines of Code:
├── Backend: ~1,200 lines
├── Frontend: ~1,800 lines
└── Documentation: ~5,000 lines
```

## 🗂️ File Organization

```
Quoday/
│
├── 📖 Documentation (root level)
│   ├── README.md
│   ├── QUICKSTART.md
│   ├── QUICK_REFERENCE.md
│   ├── ARCHITECTURE.md
│   ├── FEATURES.md
│   ├── PROJECT_SUMMARY.md
│   ├── FILE_TREE.txt
│   └── INDEX.md
│
├── ⚙️  Configuration (root level)
│   ├── package.json
│   └── .gitignore
│
├── 🖥️  backend/ (12 files)
│   ├── Configuration (3 files)
│   ├── Database (1 file)
│   ├── Server (1 file)
│   ├── Middleware (1 file)
│   ├── Routes (4 files)
│   ├── Services (3 files)
│   └── Utils (1 file)
│
└── 📱 frontend/ (13 files)
    ├── Configuration (4 files)
    ├── Navigation (1 file)
    ├── Auth Screens (3 files)
    ├── Tab Screens (4 files)
    ├── Services (3 files)
    └── Constants (1 file)
```

## 🔍 Finding Files by Purpose

### Need to...

**Setup the project?**
→ QUICKSTART.md or README.md

**Understand the architecture?**
→ ARCHITECTURE.md

**See all features?**
→ FEATURES.md

**Find a specific API endpoint?**
→ backend/src/routes/*.js

**Change UI colors?**
→ frontend/constants/index.ts

**Add a new screen?**
→ frontend/app/*.tsx

**Modify database schema?**
→ backend/prisma/schema.prisma

**Change daily notification time?**
→ backend/src/services/cronService.js

**Update quote categories?**
→ frontend/constants/index.ts + backend/src/services/quoteService.js

**Add authentication logic?**
→ backend/src/routes/auth.js + frontend/services/auth.ts

## 📝 File Naming Conventions

- **Backend**: JavaScript ES modules (.js)
- **Frontend**: TypeScript (.ts) and TSX (.tsx)
- **Routes**: Named after resource (auth.js, user.js, quotes.js)
- **Services**: Named after function (quoteService.js, notificationService.js)
- **Screens**: Named descriptively (home.tsx, welcome.tsx, onboarding.tsx)
- **Documentation**: UPPERCASE.md for important docs

## 🎯 Key Files to Start With

For developers new to the project, start with these files:

1. **QUICKSTART.md** - Get up and running
2. **backend/src/server.js** - Understand backend entry point
3. **frontend/app/_layout.tsx** - Understand frontend entry point
4. **backend/prisma/schema.prisma** - See data models
5. **frontend/app/(tabs)/home.tsx** - See main user interface
6. **ARCHITECTURE.md** - Understand system design

## 🔄 Typical Development Workflow

1. **Backend changes**: Edit files in `backend/src/`
2. **Frontend changes**: Edit files in `frontend/app/` or `frontend/services/`
3. **Database changes**: Edit `backend/prisma/schema.prisma`, then run `npm run prisma:push`
4. **Add route**: Add file to `backend/src/routes/`, register in `server.js`
5. **Add screen**: Add file to `frontend/app/`, Expo Router handles routing
6. **Update docs**: Edit appropriate .md file in root

## 📦 External Dependencies

Files that require external services:

- **backend/src/services/quoteService.js** → API Ninjas API
- **backend/src/routes/auth.js** → Google OAuth
- **backend/src/utils/prisma.js** → MongoDB Atlas
- **backend/src/services/notificationService.js** → Expo Push API
- **frontend/services/auth.ts** → Google OAuth
- **frontend/services/notifications.ts** → Expo Notifications

## 🚀 Deployment Files

Files needed for deployment:

- **backend/.env** (create from .env.example)
- **frontend/.env** (create from .env.example)
- **backend/prisma/schema.prisma** (for database setup)
- **frontend/app.json** (for EAS Build)

## ✅ File Checklist for Production

Before deploying, ensure these files are configured:

- [ ] backend/.env (with production values)
- [ ] frontend/.env (with production API URL)
- [ ] backend/prisma/schema.prisma (run prisma:push)
- [ ] frontend/app.json (correct bundle IDs)
- [ ] All .env.example files are NOT committed
- [ ] .gitignore is properly configured

---

**This index provides a complete reference to all files in the Quoday project.**

For setup instructions, see QUICKSTART.md or README.md.
