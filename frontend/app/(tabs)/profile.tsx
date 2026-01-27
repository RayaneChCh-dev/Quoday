import { useState, useEffect } from 'react';
import { View, Text, StyleSheet, ScrollView, TouchableOpacity, Alert, Switch, TextInput } from 'react-native';
import { useRouter } from 'expo-router';
import { Ionicons } from '@expo/vector-icons';
import { userAPI } from '../../services/api';
import { authService } from '../../services/auth';
import { QUOTE_CATEGORIES, Colors } from '../../constants';
import Header from '../components/header/Header';
import { TabStyles } from './TabStyle';

interface UserProfile {
  firstName: string;
  lastName: string;
  email: string;
  preferences: string[];
  notificationsOn: boolean;
  notificationTime: string;
}

export default function ProfileScreen() {
  const router = useRouter();
  const [profile, setProfile] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState(true);
  const [editingPreferences, setEditingPreferences] = useState(false);
  const [selectedCategories, setSelectedCategories] = useState<string[]>([]);

  useEffect(() => {
    fetchProfile();
  }, []);

  const fetchProfile = async () => {
    try {
      const response = await userAPI.getProfile();
      setProfile(response.data);
      setSelectedCategories(response.data.preferences || []);
      setLoading(false);
    } catch (error: any) {
      console.error('Error fetching profile:', error);
      Alert.alert('Error', 'Failed to load profile');
      setLoading(false);
    }
  };

  const handleToggleNotifications = async (value: boolean) => {
    try {
      await userAPI.updateNotifications({ notificationsOn: value });
      setProfile((prev) => prev ? { ...prev, notificationsOn: value } : null);
    } catch (error: any) {
      Alert.alert('Error', 'Failed to update notification settings');
    }
  };

  const handleSavePreferences = async () => {
    try {
      await userAPI.updatePreferences(selectedCategories);
      setProfile((prev) => prev ? { ...prev, preferences: selectedCategories } : null);
      setEditingPreferences(false);
      Alert.alert('Success', 'Preferences updated successfully');
    } catch (error: any) {
      Alert.alert('Error', 'Failed to update preferences');
    }
  };

  const toggleCategory = (categoryId: string) => {
    if (selectedCategories.includes(categoryId)) {
      setSelectedCategories(selectedCategories.filter((id) => id !== categoryId));
    } else {
      setSelectedCategories([...selectedCategories, categoryId]);
    }
  };

  const handleSignOut = () => {
    Alert.alert(
      'Sign Out',
      'Are you sure you want to sign out?',
      [
        { text: 'Cancel', style: 'cancel' },
        {
          text: 'Sign Out',
          style: 'destructive',
          onPress: async () => {
            await authService.signOut();
            router.replace('/welcome');
          },
        },
      ]
    );
  };

  if (loading || !profile) {
    return (
      <View style={TabStyles.container}>
        <View style={{ alignItems: 'center', paddingTop: 60 }}>
          <Text style={{ fontSize: 18, fontWeight: '600', color: Colors.black }}>Loading profile...</Text>
        </View>
      </View>
    );
  }

  return (
    <>
    <Header title="Profile" style={{ backgroundColor: Colors.background }} textStyle={{ color: Colors.black }} />
    <ScrollView style={TabStyles.container} showsVerticalScrollIndicator={false}>
      <View style={{ padding: 24 }}>
        <Text style={{ fontSize: 16, fontWeight: 'bold', marginBottom: 8 }}>Profile</Text>
      </View>

      {/* User Info Card */}
      <View style={{ padding: 24 }}>
        <View style={{ backgroundColor: Colors.white, borderRadius: 12, padding: 16, alignItems: 'center' }}>
          <Text style={{ fontSize: 24, fontWeight: 'bold', marginBottom: 8 }}>
            {profile.firstName.charAt(0).toUpperCase()}
          </Text>
        </View>
        <Text style={{ fontSize: 16, fontWeight: 'bold', marginBottom: 8 }}>
          {profile.firstName} {profile.lastName}
        </Text>
        <Text style={{ fontSize: 14, color: Colors.gray }}>{profile.email}</Text>
      </View>

      {/* Preferences Section */}
      <View style={{ padding: 24 }}>
        <View style={{ flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between' }}>
          <Text style={{ fontSize: 16, fontWeight: 'bold', marginBottom: 8 }}>Quote Preferences</Text>
          {!editingPreferences && (
            <TouchableOpacity onPress={() => setEditingPreferences(true)}>
              <Text style={{ fontSize: 14, color: Colors.primary }}>Edit</Text>
            </TouchableOpacity>
          )}
        </View>

        {editingPreferences ? (
          <View>
            <View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 8 }}>
              {QUOTE_CATEGORIES.map((category) => (
                <TouchableOpacity
                  key={category.id}
                  style={[
                    { backgroundColor: Colors.white, borderRadius: 12, padding: 16, alignItems: 'center' },
                    selectedCategories.includes(category.id) && { backgroundColor: Colors.primary },
                  ]}
                  onPress={() => toggleCategory(category.id)}
                >
                  <Text style={{ fontSize: 14, color: Colors.primary }}>{category.icon}</Text>
                  <Text
                    style={[
                      { fontSize: 14, color: Colors.primary },
                      selectedCategories.includes(category.id) && { color: Colors.white },
                    ]}
                  >
                    {category.label}
                  </Text>
                </TouchableOpacity>
              ))}
            </View>
            <View style={{ flexDirection: 'row', gap: 8 }}>
              <TouchableOpacity
                style={{ backgroundColor: Colors.white, borderRadius: 12, padding: 16, alignItems: 'center' }}
                onPress={() => {
                  setSelectedCategories(profile.preferences);
                  setEditingPreferences(false);
                }}
              >
                <Text style={{ fontSize: 14, color: Colors.primary }}>Cancel</Text>
              </TouchableOpacity>
              <TouchableOpacity
                style={{ backgroundColor: Colors.primary, borderRadius: 12, padding: 16, alignItems: 'center' }}
                onPress={handleSavePreferences}
              >
                <Text style={{ fontSize: 14, color: Colors.white }}>Save</Text>
              </TouchableOpacity>
            </View>
          </View>
        ) : (
          <View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 8 }}>
            {profile.preferences.length === 0 ? (
              <Text style={{ fontSize: 14, color: Colors.gray }}>No preferences set</Text>
            ) : (
              <View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 8 }}>
                {profile.preferences.map((pref) => {
                  const category = QUOTE_CATEGORIES.find((c) => c.id === pref);
                  return (
                    <View key={pref} style={{ backgroundColor: Colors.white, borderRadius: 12, padding: 16, alignItems: 'center' }}>
                      <Text style={{ fontSize: 14, color: Colors.primary }}>
                        {category?.icon} {category?.label || pref}
                      </Text>
                    </View>
                  );
                })}
              </View>
            )}
          </View>
        )}
      </View>

      {/* Notifications Section */}
      <View style={{ padding: 24 }}>
        <Text style={{ fontSize: 16, fontWeight: 'bold', marginBottom: 8 }}>Notifications</Text>

        <View style={{ flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between' }}>
          <View>
            <Text style={{ fontSize: 14, color: Colors.gray }}>Daily Quote Notification</Text>
            <Text style={{ fontSize: 12, color: Colors.gray }}>
              Receive your daily quote at {profile.notificationTime}
            </Text>
          </View>
          <Switch
            value={profile.notificationsOn}
            onValueChange={handleToggleNotifications}
            trackColor={{ false: Colors.lightGray, true: Colors.primary }}
            thumbColor={Colors.white}
          />
        </View>
      </View>

      {/* Sign Out */}
      <View style={{ padding: 24 }}>
        <TouchableOpacity style={{ flexDirection: 'row', alignItems: 'center', gap: 8 }} onPress={handleSignOut}>
          <Ionicons name="log-out-outline" size={20} color={Colors.error} />
          <Text style={{ fontSize: 14, color: Colors.error }}>Sign Out</Text>
        </TouchableOpacity>
      </View>

      <View style={{ padding: 24 }}>
        <Text style={{ fontSize: 12, color: Colors.gray }}>Quoday v1.0.0</Text>
      </View>
    </ScrollView>
    </>
  );
}
