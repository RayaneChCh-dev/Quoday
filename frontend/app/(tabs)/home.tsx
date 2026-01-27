import { useState, useEffect } from 'react';
import { View, Text, StyleSheet, TouchableOpacity, ScrollView, RefreshControl, Alert, Share } from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { quotesAPI, favoritesAPI } from '../../services/api';
import { Colors } from '../../constants';
import Header from '../components/header/Header';
import { TabStyles } from './TabStyle';

interface Quote {
  quote: string;
  author: string;
  category?: string;
  date?: string;
}

export default function HomeScreen() {
  const [quote, setQuote] = useState<Quote | null>(null);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [isFavorite, setIsFavorite] = useState(false);

  useEffect(() => {
    fetchTodayQuote();
  }, []);

  const fetchTodayQuote = async () => {
    try {
      const response = await quotesAPI.getTodayQuote();
      setQuote(response.data);
      setLoading(false);
    } catch (error: any) {
      console.error('Error fetching quote:', error);
      Alert.alert('Error', 'Failed to load today\'s quote');
      setLoading(false);
    }
  };

  const onRefresh = async () => {
    setRefreshing(true);
    await fetchTodayQuote();
    setRefreshing(false);
  };

  const handleShare = async () => {
    if (!quote) return;

    try {
      await Share.share({
        message: `"${quote.quote}"\n\n— ${quote.author}\n\nShared from Quoday`,
      });
    } catch (error: any) {
      console.error('Error sharing:', error);
    }
  };

  const handleFavorite = async () => {
    if (!quote) return;

    try {
      if (isFavorite) {
        Alert.alert('Info', 'Quote is already in your favorites');
        return;
      }

      await favoritesAPI.add({
        quoteText: quote.quote,
        author: quote.author,
        category: quote.category,
      });

      setIsFavorite(true);
      Alert.alert('Success', 'Added to favorites!');
    } catch (error: any) {
      if (error.response?.data?.error?.includes('already')) {
        setIsFavorite(true);
        Alert.alert('Info', 'This quote is already in your favorites');
      } else {
        Alert.alert('Error', 'Failed to add to favorites');
      }
    }
  };

  if (loading) {
    return (
      <View style={TabStyles.container}>
        <View style={{ alignItems: 'center', paddingTop: 60 }}>
          <Text style={{ fontSize: 18, fontWeight: '600', color: Colors.black }}>Loading today's quote...</Text>
        </View>
      </View>
    );
  }

  return (
    <>
      <Header title="Home" style={{ backgroundColor: Colors.background }} textStyle={{ color: Colors.black }} />
    <ScrollView
      style={TabStyles.container}
      refreshControl={
        <RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor={Colors.primary} />
      }
    >
      {quote ? (
        <View style={{ padding: 24 }}>
          <View style={{ backgroundColor: Colors.white, borderRadius: 20, padding: 32, marginBottom: 24, shadowColor: '#000', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.1, shadowRadius: 8, elevation: 3 }}>
            <Text style={{ fontSize: 48, color: Colors.primary, opacity: 0.2, marginBottom: 16 }}>"</Text>
            <Text style={{ fontSize: 22, lineHeight: 34, color: Colors.black, marginBottom: 20, fontStyle: 'italic' }}>{quote.quote}</Text>
            <Text style={{ fontSize: 16, color: Colors.gray, fontWeight: '600', marginBottom: 16 }}>— {quote.author}</Text>
            {quote.category && (
              <View style={{ alignSelf: 'flex-start', backgroundColor: '#EEF2FF', paddingHorizontal: 12, paddingVertical: 6, borderRadius: 8 }}>
                <Text style={{ fontSize: 12, color: Colors.primary, fontWeight: '600', textTransform: 'capitalize' }}>{quote.category}</Text>
              </View>
            )}
          </View>

          <View style={{ flexDirection: 'row', gap: 12, marginBottom: 24 }}>
            <TouchableOpacity style={{ flex: 1, backgroundColor: Colors.white, borderRadius: 12, padding: 16, flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 8, borderWidth: 1, borderColor: Colors.border }} onPress={handleShare}>
              <Ionicons name="share-social" size={24} color={Colors.primary} />
              <Text style={{ fontSize: 16, color: Colors.primary, fontWeight: '600' }}>Share</Text>
            </TouchableOpacity>

            <TouchableOpacity
              style={{ flex: 1, backgroundColor: Colors.white, borderRadius: 12, padding: 16, flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 8, borderWidth: 1, borderColor: Colors.border }}
              onPress={handleFavorite}
            >
              <Ionicons
                name={isFavorite ? 'heart' : 'heart-outline'}
                size={24}
                color={isFavorite ? Colors.error : Colors.primary}
              />
              <Text style={{ fontSize: 16, color: isFavorite ? Colors.error : Colors.primary, fontWeight: '600' }}>
                {isFavorite ? 'Favorited' : 'Favorite'}
              </Text>
            </TouchableOpacity>
          </View>

          <View style={{ backgroundColor: '#EEF2FF', borderRadius: 12, padding: 16, flexDirection: 'row', alignItems: 'center', gap: 12 }}>
            <Ionicons name="notifications" size={20} color={Colors.primary} />
            <Text style={{ flex: 1, fontSize: 14, color: Colors.primary, lineHeight: 20 }}>
              You'll receive a new quote tomorrow at your scheduled time
            </Text>
          </View>
        </View>
      ) : (
        <View style={{ alignItems: 'center', paddingTop: 60, paddingHorizontal: 24 }}>
          <Text style={{ fontSize: 64, marginBottom: 16 }}>📭</Text>
          <Text style={{ fontSize: 18, fontWeight: '600', color: Colors.black, marginBottom: 8 }}>Waiting for today's quote...</Text>
          <Text style={{ fontSize: 14, color: Colors.gray }}>Pull down to refresh</Text>
        </View>
      )}
    </ScrollView>
    </>
  );
}
