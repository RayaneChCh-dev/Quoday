import * as SecureStore from 'expo-secure-store';
import * as Google from 'expo-auth-session/providers/google';
import * as WebBrowser from 'expo-web-browser';
import { authAPI } from './api';

WebBrowser.maybeCompleteAuthSession();

const GOOGLE_CLIENT_ID = process.env.EXPO_PUBLIC_GOOGLE_CLIENT_ID || '';
const IOS_CLIENT_ID = process.env.EXPO_PUBLIC_GOOGLE_IOS_CLIENT_ID || '';
const ANDROID_CLIENT_ID = process.env.EXPO_PUBLIC_GOOGLE_ANDROID_CLIENT_ID || '';

export const useGoogleAuth = () => {
  const [request, response, promptAsync] = Google.useAuthRequest({
    iosClientId: IOS_CLIENT_ID,
    androidClientId: ANDROID_CLIENT_ID,
    webClientId: GOOGLE_CLIENT_ID,
  });

  return { request, response, promptAsync };
};

export const authService = {
  async saveToken(token: string) {
    await SecureStore.setItemAsync('authToken', token);
  },

  async getToken() {
    return await SecureStore.getItemAsync('authToken');
  },

  async removeToken() {
    await SecureStore.deleteItemAsync('authToken');
  },

  async isAuthenticated() {
    const token = await this.getToken();
    return !!token;
  },

  async signInWithGoogle(idToken: string) {
    try {
      const response = await authAPI.googleSignIn(idToken);
      const { token, user } = response.data;

      await this.saveToken(token);
      return { token, user };
    } catch (error: any) {
      throw new Error(error.response?.data?.error || 'Failed to sign in');
    }
  },

  async signOut() {
    await this.removeToken();
  },
};
