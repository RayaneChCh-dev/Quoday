# Quoday - Quick Start Guide

Get Quoday up and running in 10 minutes!

## Step 1: Get API Keys (5 minutes)

### API Ninjas (2 min)
1. Visit https://api-ninjas.com/
2. Click "Sign Up" (top right)
3. Verify email
4. Go to "My Account" → Copy your API key
5. Save for later: `API_NINJAS_KEY=your-key-here`

### MongoDB Atlas (3 min)
1. Visit https://www.mongodb.com/cloud/atlas
2. Sign up and create a free cluster
3. Click "Connect" → "Connect your application"
4. Copy connection string
5. Replace `<password>` with your password
6. Save for later: `DATABASE_URL=mongodb+srv://...`

## Step 2: Google OAuth (5 minutes)

1. Go to https://console.cloud.google.com/
2. Create new project: "Quoday"
3. Enable APIs: "Google+ API" (search in API Library)
4. Create credentials:
   - **OAuth 2.0 Client IDs** → **Web application**
   - Name: "Quoday Web"
   - Copy Client ID → Save as `GOOGLE_CLIENT_ID`

**For mobile (optional now, required for builds):**
- Create **Android** client → Copy Client ID
- Create **iOS** client → Copy Client ID

## Step 3: Backend Setup (2 minutes)

```bash
# Navigate to backend
cd backend

# Install dependencies
npm install

# Create .env file
cat > .env << EOF
DATABASE_URL="mongodb+srv://your-connection-string"
JWT_SECRET="$(openssl rand -base64 32)"
GOOGLE_CLIENT_ID="your-google-client-id.apps.googleusercontent.com"
API_NINJAS_KEY="your-api-ninjas-key"
PORT=3000
NODE_ENV=development
EOF

# Setup database
npm run prisma:generate
npm run prisma:push

# Start server
npm run dev
```

✅ Backend running at http://localhost:3000

## Step 4: Frontend Setup (3 minutes)

**Open a NEW terminal window**

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Create .env file
cat > .env << EOF
EXPO_PUBLIC_API_URL=http://localhost:3000
EXPO_PUBLIC_GOOGLE_CLIENT_ID=your-google-web-client-id.apps.googleusercontent.com
EXPO_PUBLIC_GOOGLE_IOS_CLIENT_ID=same-as-above-for-now
EXPO_PUBLIC_GOOGLE_ANDROID_CLIENT_ID=same-as-above-for-now
EXPO_PUBLIC_ENV=development
EOF

# Start Expo
npx expo start
```

✅ Scan QR code with Expo Go app or press 'w' for web

## Step 5: Test the App!

1. **Sign In**: Click "Continue with Google"
2. **Onboarding**:
   - Enter your name
   - Select 3-5 quote categories
3. **Home Screen**: See your first quote!
4. **Test Features**:
   - ❤️ Add to favorites
   - 🔗 Share quote
   - 📱 Check Favorites tab
   - 👤 View Profile

## Common Issues

### "Cannot connect to server"
- ✅ Check backend is running (Step 3)
- ✅ Check URL in frontend/.env matches backend port

### "Invalid Google Token"
- ✅ Verify GOOGLE_CLIENT_ID in both backend/.env and frontend/.env
- ✅ Use the **Web application** Client ID

### Database connection failed
- ✅ Check DATABASE_URL format
- ✅ Ensure password doesn't have special characters (use simple password)
- ✅ MongoDB Atlas: Add IP 0.0.0.0/0 to network access (Security → Network Access)

## Testing Push Notifications

Push notifications require a physical device (not web/simulator).

1. Install Expo Go on your phone
2. Scan QR code from `npx expo start`
3. Complete onboarding → Allow notifications
4. Test manual send:
   ```bash
   # Get your JWT token from app (check AsyncStorage or login response)
   curl -X POST -H "Authorization: Bearer YOUR_TOKEN" \
     http://localhost:3000/admin/trigger-daily-quote
   ```

## Next Steps

- ⭐ Read full README.md for deployment
- 🚀 Build for production with EAS Build
- 📱 Customize app icon and splash screen
- 🎨 Adjust colors in `frontend/constants/index.ts`

## Need Help?

Check the main README.md for detailed troubleshooting.

---

**Total Setup Time: ~10 minutes**

Enjoy your daily dose of inspiration! ✨
