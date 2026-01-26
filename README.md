# Quoday - Daily Inspirational Quotes App

A complete mobile application that delivers one personalized inspirational quote per day via push notification.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Setup Instructions](#setup-instructions)
  - [1. API Ninjas Setup](#1-api-ninjas-setup)
  - [2. MongoDB Setup](#2-mongodb-setup)
  - [3. Google OAuth Setup](#3-google-oauth-setup)
  - [4. Backend Setup](#4-backend-setup)
  - [5. Frontend Setup](#5-frontend-setup)
- [Testing](#testing)
- [Deployment](#deployment)
- [Troubleshooting](#troubleshooting)

## ✨ Features

- **Google Authentication**: Secure sign-in with Google OAuth
- **Personalized Quotes**: Daily quotes based on user preferences
- **Push Notifications**: Receive quotes via Expo push notifications
- **Favorites**: Save and manage favorite quotes
- **Share**: Share quotes to social media and messaging apps
- **Customizable**: Choose quote categories and notification time

## 🛠 Tech Stack

### Frontend
- React Native (Expo SDK 52)
- Expo Router (file-based navigation)
- TypeScript
- Expo Notifications
- Expo Auth Session

### Backend
- Node.js + Express
- Prisma ORM
- MongoDB Atlas
- JWT Authentication
- Expo Server SDK
- Node-cron (scheduled jobs)

### External APIs
- API Ninjas Quotes API
- Google OAuth 2.0

## 📁 Project Structure

```
Quoday/
├── backend/
│   ├── prisma/
│   │   └── schema.prisma
│   ├── src/
│   │   ├── middleware/
│   │   │   └── auth.js
│   │   ├── routes/
│   │   │   ├── auth.js
│   │   │   ├── user.js
│   │   │   ├── quotes.js
│   │   │   └── favorites.js
│   │   ├── services/
│   │   │   ├── quoteService.js
│   │   │   ├── notificationService.js
│   │   │   └── cronService.js
│   │   ├── utils/
│   │   │   └── prisma.js
│   │   └── server.js
│   ├── package.json
│   └── .env
│
└── frontend/
    ├── app/
    │   ├── (tabs)/
    │   │   ├── _layout.tsx
    │   │   ├── home.tsx
    │   │   ├── favorites.tsx
    │   │   └── profile.tsx
    │   ├── _layout.tsx
    │   ├── index.tsx
    │   ├── welcome.tsx
    │   └── onboarding.tsx
    ├── services/
    │   ├── api.ts
    │   ├── auth.ts
    │   └── notifications.ts
    ├── constants/
    │   └── index.ts
    ├── app.json
    ├── package.json
    └── .env
```

## 📦 Prerequisites

- **Node.js**: v18 or higher
- **npm** or **yarn**
- **Expo CLI**: `npm install -g expo-cli`
- **MongoDB Atlas** account (free tier)
- **API Ninjas** account (free)
- **Google Cloud Console** account
- **Expo account** (for push notifications)

## 🚀 Setup Instructions

### 1. API Ninjas Setup

1. Go to [API Ninjas](https://api-ninjas.com/)
2. Sign up for a free account
3. Navigate to **My Account** → **API Keys**
4. Copy your API key

### 2. MongoDB Setup

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a free account and cluster
3. Click **Connect** → **Connect your application**
4. Copy the connection string
5. Replace `<password>` with your database user password
6. Replace `<dbname>` with `quoday`

Example: `mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/quoday?retryWrites=true&w=majority`

### 3. Google OAuth Setup

#### Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable **Google+ API**

#### Create OAuth Credentials

1. Go to **APIs & Services** → **Credentials**
2. Click **Create Credentials** → **OAuth client ID**

#### For Web (Backend)
- Application type: **Web application**
- Authorized redirect URIs: `http://localhost:3000/auth/google/callback`
- Copy the **Client ID**

#### For Android
1. Create **Android** OAuth client
2. Get your app's SHA-1 fingerprint:
   ```bash
   cd frontend
   keytool -list -v -keystore ~/.android/debug.keystore -alias androiddebugkey -storepass android -keypass android
   ```
3. Enter package name: `com.yourcompany.quoday`
4. Copy the **Android Client ID**

#### For iOS
1. Create **iOS** OAuth client
2. Enter bundle ID: `com.yourcompany.quoday`
3. Copy the **iOS Client ID**

### 4. Backend Setup

```bash
cd backend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Edit .env with your credentials
nano .env
```

**Edit `.env` file:**

```env
DATABASE_URL="mongodb+srv://username:password@cluster.mongodb.net/quoday?retryWrites=true&w=majority"
JWT_SECRET="your-super-secret-jwt-key-min-32-characters-long"
GOOGLE_CLIENT_ID="your-google-web-client-id.apps.googleusercontent.com"
API_NINJAS_KEY="your-api-ninjas-key"
PORT=3000
NODE_ENV=development
```

**Initialize Prisma and start server:**

```bash
# Generate Prisma client
npm run prisma:generate

# Push schema to database
npm run prisma:push

# Start development server
npm run dev
```

Server should be running at `http://localhost:3000`

### 5. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Edit .env with your credentials
nano .env
```

**Edit `.env` file:**

```env
EXPO_PUBLIC_API_URL=http://localhost:3000
EXPO_PUBLIC_GOOGLE_CLIENT_ID=your-google-web-client-id.apps.googleusercontent.com
EXPO_PUBLIC_GOOGLE_IOS_CLIENT_ID=your-ios-client-id.apps.googleusercontent.com
EXPO_PUBLIC_GOOGLE_ANDROID_CLIENT_ID=your-android-client-id.apps.googleusercontent.com
EXPO_PUBLIC_ENV=development
```

**Update app.json:**

Edit `frontend/app.json` and update:
- `ios.bundleIdentifier`: Your unique iOS bundle ID
- `android.package`: Your unique Android package name

**Start Expo development server:**

```bash
npx expo start
```

**Run on device/emulator:**
- Press `a` for Android emulator
- Press `i` for iOS simulator
- Scan QR code with Expo Go app on physical device

## 🧪 Testing

### Test Backend Endpoints

```bash
# Health check
curl http://localhost:3000/health

# Get quote categories (requires auth)
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" http://localhost:3000/quotes/categories
```

### Test Google Sign-In

1. Open the app in Expo Go
2. Click "Continue with Google"
3. Sign in with your Google account
4. Complete onboarding flow

### Test Daily Quote

1. After onboarding, navigate to Home screen
2. You should see today's quote
3. Pull to refresh to fetch a new quote (only once per day)

### Test Push Notifications

#### Register for Notifications
1. Complete onboarding (notifications are registered automatically)
2. Allow notification permissions when prompted

#### Manual Test (Backend)
```bash
# Trigger daily quote job manually (for all users)
curl -X POST -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  http://localhost:3000/admin/trigger-daily-quote
```

#### Production Test
The cron job runs daily at **00:05 UTC**. Each user receives their personalized quote based on:
- Their selected preferences
- Their notification time setting (default: 8:00 AM local time)

### Test Favorites

1. On Home screen, click the "Favorite" button
2. Navigate to Favorites tab
3. Verify quote appears in list
4. Test share and delete functionality

## 🚀 Deployment

### Backend Deployment (Heroku/Railway/Render)

1. Set environment variables in hosting platform
2. Deploy backend code
3. Run Prisma migrations: `npm run prisma:push`
4. Update frontend `.env` with production API URL

### Frontend Deployment (EAS Build)

```bash
cd frontend

# Install EAS CLI
npm install -g eas-cli

# Login to Expo
eas login

# Configure project
eas build:configure

# Build for Android
eas build --platform android

# Build for iOS
eas build --platform ios
```

## 🐛 Troubleshooting

### "Invalid Google Token" Error

**Cause**: Google OAuth configuration mismatch

**Solution**:
1. Verify all 3 Google Client IDs are correct (Web, iOS, Android)
2. Ensure bundle IDs match in `app.json` and Google Console
3. Check SHA-1 fingerprint is correct for Android

### "Failed to fetch quote" Error

**Cause**: API Ninjas API key invalid or rate limit exceeded

**Solution**:
1. Verify API_NINJAS_KEY in backend `.env`
2. Check API Ninjas dashboard for usage limits
3. Free tier: 10,000 requests/month

### Push Notifications Not Working

**Cause**: Expo push token not registered or invalid

**Solution**:
1. Ensure physical device is used (not simulator for iOS)
2. Allow notification permissions in device settings
3. Check backend logs for push token registration
4. Verify `expoPushToken` is saved in user database record

### "Cannot connect to server" Error

**Cause**: Backend not running or wrong API URL

**Solution**:
1. Ensure backend is running: `cd backend && npm run dev`
2. Check `EXPO_PUBLIC_API_URL` in frontend `.env`
3. For physical device testing, use your computer's local IP:
   ```env
   EXPO_PUBLIC_API_URL=http://192.168.1.X:3000
   ```
4. Find your IP:
   - Mac/Linux: `ifconfig | grep inet`
   - Windows: `ipconfig`

### Database Connection Failed

**Cause**: Invalid MongoDB connection string

**Solution**:
1. Check DATABASE_URL in backend `.env`
2. Verify password doesn't contain special characters (URL encode if needed)
3. Ensure MongoDB Atlas network access allows your IP
4. Test connection: `npm run prisma:studio`

## 📝 API Documentation

### Authentication

#### POST /auth/google
Sign in with Google OAuth token

**Request:**
```json
{
  "idToken": "google-id-token"
}
```

**Response:**
```json
{
  "token": "jwt-token",
  "user": {
    "id": "user-id",
    "email": "user@example.com",
    "firstName": "John",
    "lastName": "Doe",
    "preferences": ["inspirational", "motivational"],
    "notificationTime": "08:00",
    "notificationsOn": true
  }
}
```

### User Endpoints

All user endpoints require `Authorization: Bearer <token>` header.

#### GET /user/profile
Get current user profile

#### PATCH /user/profile
Update user profile (firstName, lastName)

#### PATCH /user/preferences
Update quote preferences

**Request:**
```json
{
  "preferences": ["inspirational", "motivational", "life"]
}
```

#### PATCH /user/notifications
Update notification settings

**Request:**
```json
{
  "expoPushToken": "ExponentPushToken[xxx]",
  "notificationTime": "08:00",
  "notificationsOn": true
}
```

### Quote Endpoints

#### GET /quotes/today
Get today's personalized quote for user

**Response:**
```json
{
  "quote": "The only way to do great work is to love what you do.",
  "author": "Steve Jobs",
  "category": "inspirational",
  "date": "2025-01-26",
  "cached": false
}
```

#### GET /quotes/categories
Get available quote categories

### Favorites Endpoints

#### GET /favorites
Get all user favorites

#### POST /favorites
Add quote to favorites

**Request:**
```json
{
  "quoteText": "The quote text",
  "author": "Author Name",
  "category": "inspirational"
}
```

#### DELETE /favorites/:id
Remove favorite by ID

## 📄 License

MIT License

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first.

## 📧 Support

For issues and questions, please open an issue on GitHub.

---

**Built with ❤️ using Expo, Node.js, and API Ninjas**
