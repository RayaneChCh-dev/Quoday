import { useState, useEffect } from 'react';
import { View, Text, StyleSheet, FlatList, TouchableOpacity, Alert, Share, ScrollView } from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { favoritesAPI } from '../../services/api';
import { Colors } from '../../constants';
import Header from '../components/header/Header';
import { TabStyles } from './TabStyle';

interface Favorite {
  id: string;
  quoteText: string;
  author: string;
  category?: string;
  savedAt: string;
}

export default function FavoritesScreen() {
  const [favorites, setFavorites] = useState<Favorite[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchFavorites();
  }, []);

  const fetchFavorites = async () => {
    try {
      const response = await favoritesAPI.getAll();
      setFavorites(response.data);
      setLoading(false);
    } catch (error: any) {
      console.error('Error fetching favorites:', error);
      Alert.alert('Error', 'Failed to load favorites');
      setLoading(false);
    }
  };

  const handleShare = async (favorite: Favorite) => {
    try {
      await Share.share({
        message: `"${favorite.quoteText}"\n\n— ${favorite.author}\n\nShared from Quoday`,
      });
    } catch (error: any) {
      console.error('Error sharing:', error);
    }
  };

  const handleDelete = async (id: string) => {
    Alert.alert(
      'Remove Favorite',
      'Are you sure you want to remove this quote from favorites?',
      [
        { text: 'Cancel', style: 'cancel' },
        {
          text: 'Remove',
          style: 'destructive',
          onPress: async () => {
            try {
              await favoritesAPI.delete(id);
              setFavorites(favorites.filter((fav) => fav.id !== id));
            } catch (error: any) {
              Alert.alert('Error', 'Failed to remove favorite');
            }
          },
        },
      ]
    );
  };

  const renderItem = ({ item }: { item: Favorite }) => (
    <View style={{ padding: 4 }}>
      <View style={{ marginBottom: 16 }}>
        <Text style={{ fontSize: 16, fontWeight: 'bold' }}>"{item.quoteText}"</Text>
        <Text style={{ fontSize: 14, color: Colors.gray }}>— {item.author}</Text>
        {item.category && (
          <View style={{ marginBottom: 16 }}>
            <Text style={{ fontSize: 12, color: Colors.gray }}>{item.category}</Text>
          </View>
        )}
      </View>

      <View style={{ marginBottom: 16, flexDirection: 'row', gap: 16 }} >
        <TouchableOpacity
          onPress={() => handleShare(item)}
        >
          <Ionicons name="share-social-outline" size={20} color={Colors.primary} />
        </TouchableOpacity>
        <TouchableOpacity
          onPress={() => handleDelete(item.id)}
        >
          <Ionicons name="trash-outline" size={20} color={Colors.error} />
        </TouchableOpacity>
      </View>
    </View>
  );

  if (loading) {
    return (
      <Text>Loading favorites...</Text>
    );
  }

  return (
    <>
      <Header title="Favorites" style={{ backgroundColor: Colors.background }} textStyle={{ color: Colors.black }} />
      <ScrollView style={TabStyles.container}>
      {favorites.length === 0 ? (
        <View style={{ alignItems: 'center', paddingTop: 60, paddingHorizontal: 24 }}>
          <Text style={{ fontSize: 64, marginBottom: 16 }}>❤️</Text>
          <Text style={{ fontSize: 18, fontWeight: '600', color: Colors.black, marginBottom: 8 }}>No favorites yet</Text>
          <Text style={{ fontSize: 14, color: Colors.gray }}>
            Save your favorite quotes from the home screen
          </Text>
        </View>
      ) : (
        <FlatList
          data={favorites}
          renderItem={renderItem}
          keyExtractor={(item) => item.id}
          contentContainerStyle={{ padding: 24 }}
          showsVerticalScrollIndicator={false}
        />
      )}
      </ScrollView>
    </>
  );
}