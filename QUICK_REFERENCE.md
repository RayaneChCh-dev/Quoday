# Quoday - Developer Quick Reference Card

## 🚀 Quick Start Commands

```bash
# One-time setup
npm run install-all            # Install all dependencies
cd backend && npm run prisma:push && cd ..  # Setup database

# Daily development
npm run backend                # Start backend (Terminal 1)
npm run frontend               # Start frontend (Terminal 2)

# Or run both together (if concurrently installed)
npm run dev
```

## 🔑 Required API Keys

1. **API Ninjas**: https://api-ninjas.com/ → "My Account" → Copy API key
2. **MongoDB Atlas**: https://mongodb.com/cloud/atlas → Create cluster → Get connection string
3. **Google OAuth**: https://console.cloud.google.com/ → Create OAuth client → Copy Client IDs (Web, iOS, Android)

## 📝 Environment Variables

### Backend (.env)
```env
DATABASE_URL="mongodb+srv://..."
JWT_SECRET="random-32-char-string"
GOOGLE_CLIENT_ID="xxx.apps.googleusercontent.com"
API_NINJAS_KEY="your-key"
PORT=3000
```

### Frontend (.env)
```env
EXPO_PUBLIC_API_URL="http://localhost:3000"
EXPO_PUBLIC_GOOGLE_CLIENT_ID="xxx.apps.googleusercontent.com"
EXPO_PUBLIC_GOOGLE_IOS_CLIENT_ID="xxx.apps.googleusercontent.com"
EXPO_PUBLIC_GOOGLE_ANDROID_CLIENT_ID="xxx.apps.googleusercontent.com"
```

## 🔍 Troubleshooting

| Issue | Solution |
|-------|----------|
| Cannot connect to server | Check backend is running, verify API URL |
| Invalid Google token | Verify all 3 Client IDs are correct |
| Database connection failed | Check MongoDB URL, add IP 0.0.0.0/0 to network access |
| Push notifications not working | Use physical device, check permissions |
| Build failed | Delete node_modules, run `npm install` again |

## 📱 Testing Checklist

- [ ] Sign in with Google
- [ ] Complete onboarding (name + preferences)
- [ ] See today's quote on home screen
- [ ] Add quote to favorites
- [ ] Share quote
- [ ] View favorites list
- [ ] Delete favorite
- [ ] Edit preferences in profile
- [ ] Toggle notifications
- [ ] Sign out and sign back in

## 🛠️ Useful Commands

```bash
# Backend
cd backend
npm run dev                    # Start with auto-reload
npm run prisma:studio          # Open database GUI
npm run prisma:generate        # Regenerate Prisma client

# Frontend
cd frontend
npx expo start                 # Start dev server
npx expo start --clear         # Clear cache and start
npx expo install --check       # Check for updates
eas build --platform android   # Build for Android
eas build --platform ios       # Build for iOS

# Database
cd backend
npx prisma db push             # Push schema to DB
npx prisma studio              # Open DB GUI
npx prisma generate            # Generate client
```

## 📍 API Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | /auth/google | No | Google sign-in |
| GET | /user/profile | Yes | Get user data |
| PATCH | /user/preferences | Yes | Update categories |
| GET | /quotes/today | Yes | Get daily quote |
| GET | /favorites | Yes | List favorites |
| POST | /favorites | Yes | Add favorite |
| DELETE | /favorites/:id | Yes | Remove favorite |

## 🎨 UI Components

- **Home**: Daily quote card + actions
- **Favorites**: List of saved quotes
- **Profile**: User info + settings
- **Onboarding**: 2-step setup flow
- **Welcome**: Landing + Google sign-in

## 📦 Main Dependencies

### Backend
- `express` - Web framework
- `@prisma/client` - Database ORM
- `jsonwebtoken` - JWT auth
- `google-auth-library` - Google OAuth
- `expo-server-sdk` - Push notifications
- `node-cron` - Job scheduler
- `axios` - HTTP client

### Frontend
- `expo` - Framework
- `expo-router` - Navigation
- `expo-auth-session` - Google OAuth
- `expo-notifications` - Push notifications
- `expo-secure-store` - Secure storage
- `axios` - API client

## 🗂️ File Locations

```
backend/
  src/server.js              → Main server
  src/routes/quotes.js       → Quote endpoints
  src/services/cronService.js → Daily notifications
  prisma/schema.prisma       → Database models

frontend/
  app/(tabs)/home.tsx        → Main screen
  app/onboarding.tsx         → Setup flow
  services/api.ts            → API client
  services/auth.ts           → Auth logic
```

## 🧪 Manual Testing

### Test Daily Quote
```bash
curl -H "Authorization: Bearer YOUR_TOKEN" \
  http://localhost:3000/quotes/today
```

### Test Notification Send
```bash
curl -X POST -H "Authorization: Bearer YOUR_TOKEN" \
  http://localhost:3000/admin/trigger-daily-quote
```

## 📊 Database Models

### User
- googleId, email, firstName, lastName
- preferences[], expoPushToken
- notificationTime, notificationsOn
- lastQuoteDate, lastQuoteText, lastQuoteAuthor

### Favorite
- userId, quoteText, author, category, savedAt

## 🎯 Key Features

1. ✅ Google authentication
2. ✅ Personalized daily quotes
3. ✅ Push notifications (cron job)
4. ✅ Favorites management
5. ✅ Share functionality
6. ✅ User preferences

## 🚦 Server Status

```bash
# Check backend
curl http://localhost:3000/health

# Check database
cd backend && npm run prisma:studio
```

## 📚 Documentation Files

- `README.md` - Complete setup guide
- `QUICKSTART.md` - 10-minute setup
- `ARCHITECTURE.md` - System design
- `FEATURES.md` - Feature list
- `PROJECT_SUMMARY.md` - Overview
- `FILE_TREE.txt` - File structure

## 🔄 Git Workflow

```bash
git add .
git commit -m "feat: add feature name"
git push origin main
```

## 🚀 Deployment

### Backend (Railway/Heroku)
1. Create account
2. Connect Git repo
3. Set environment variables
4. Deploy

### Frontend (EAS Build)
```bash
npm install -g eas-cli
eas login
eas build:configure
eas build --platform android
eas build --platform ios
```

## ⚡ Performance Tips

- Use `npx expo start --clear` if app is slow
- Restart backend after Prisma schema changes
- Clear Expo cache: delete .expo folder
- Use physical device for best performance

## 🎓 Resources

- Expo Docs: https://docs.expo.dev/
- Prisma Docs: https://www.prisma.io/docs
- API Ninjas: https://api-ninjas.com/api/quotes
- MongoDB Atlas: https://www.mongodb.com/docs/atlas/

---

**Quick Help**: Check README.md → Troubleshooting section for detailed solutions
