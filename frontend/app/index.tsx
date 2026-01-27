import { useEffect } from 'react';
import { useRouter } from 'expo-router';
import { View, ActivityIndicator, StyleSheet } from 'react-native';
import { authService } from '../services/auth';
import { Colors } from '../constants';

export default function Index() {
  const router = useRouter();

  useEffect(() => {
    checkAuth();
  }, []);

  const checkAuth = async () => {
    try {
      const isAuthenticated = await authService.isAuthenticated();

      // Small delay for splash effect
      await new Promise((resolve) => setTimeout(resolve, 1000));

      if (!isAuthenticated) {
        router.replace('/(tabs)/home');
      } else {
        router.replace('/welcome');
      }
    } catch (error) {
      console.error('Auth check error:', error);
      router.replace('/welcome');
    }
  };

  return (
    <View style={styles.container}>
      <ActivityIndicator size="large" color={Colors.primary} />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: Colors.background,
  },
});
