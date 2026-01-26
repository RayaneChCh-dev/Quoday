import { useState, useEffect } from 'react';
import { View, Text, StyleSheet, TouchableOpacity, ScrollView, RefreshControl, Alert, Share } from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { quotesAPI, favoritesAPI } from '../../services/api';
import { Colors } from '../../constants';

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
      <View style={styles.container}>
        <View style={styles.loadingContainer}>
          <Text style={styles.loadingText}>Loading today's quote...</Text>
        </View>
      </View>
    );
  }

  return (
    <ScrollView
      style={styles.container}
      refreshControl={
        <RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor={Colors.primary} />
      }
    >
      <View style={styles.header}>
        <Text style={styles.headerTitle}>✨ Quoday</Text>
        <Text style={styles.headerSubtitle}>Your daily inspiration</Text>
      </View>

      {quote ? (
        <View style={styles.quoteContainer}>
          <View style={styles.quoteCard}>
            <Text style={styles.quoteIcon}>"</Text>
            <Text style={styles.quoteText}>{quote.quote}</Text>
            <Text style={styles.authorText}>— {quote.author}</Text>
            {quote.category && (
              <View style={styles.categoryBadge}>
                <Text style={styles.categoryText}>{quote.category}</Text>
              </View>
            )}
          </View>

          <View style={styles.actions}>
            <TouchableOpacity style={styles.actionButton} onPress={handleShare}>
              <Ionicons name="share-social" size={24} color={Colors.primary} />
              <Text style={styles.actionText}>Share</Text>
            </TouchableOpacity>

            <TouchableOpacity
              style={[styles.actionButton, isFavorite && styles.actionButtonActive]}
              onPress={handleFavorite}
            >
              <Ionicons
                name={isFavorite ? 'heart' : 'heart-outline'}
                size={24}
                color={isFavorite ? Colors.error : Colors.primary}
              />
              <Text style={[styles.actionText, isFavorite && styles.actionTextActive]}>
                {isFavorite ? 'Favorited' : 'Favorite'}
              </Text>
            </TouchableOpacity>
          </View>

          <View style={styles.infoCard}>
            <Ionicons name="notifications" size={20} color={Colors.primary} />
            <Text style={styles.infoText}>
              You'll receive a new quote tomorrow at your scheduled time
            </Text>
          </View>
        </View>
      ) : (
        <View style={styles.emptyContainer}>
          <Text style={styles.emptyIcon}>📭</Text>
          <Text style={styles.emptyText}>Waiting for today's quote...</Text>
          <Text style={styles.emptySubtext}>Pull down to refresh</Text>
        </View>
      )}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: Colors.background,
  },
  loadingContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    paddingTop: 100,
  },
  loadingText: {
    fontSize: 16,
    color: Colors.gray,
  },
  header: {
    paddingHorizontal: 24,
    paddingTop: 60,
    paddingBottom: 20,
  },
  headerTitle: {
    fontSize: 32,
    fontWeight: 'bold',
    color: Colors.black,
    marginBottom: 4,
  },
  headerSubtitle: {
    fontSize: 16,
    color: Colors.gray,
  },
  quoteContainer: {
    paddingHorizontal: 24,
  },
  quoteCard: {
    backgroundColor: Colors.white,
    borderRadius: 20,
    padding: 32,
    marginBottom: 24,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 8,
    elevation: 3,
  },
  quoteIcon: {
    fontSize: 48,
    color: Colors.primary,
    opacity: 0.2,
    marginBottom: 16,
  },
  quoteText: {
    fontSize: 22,
    lineHeight: 34,
    color: Colors.black,
    marginBottom: 20,
    fontStyle: 'italic',
  },
  authorText: {
    fontSize: 16,
    color: Colors.gray,
    fontWeight: '600',
    marginBottom: 16,
  },
  categoryBadge: {
    alignSelf: 'flex-start',
    backgroundColor: '#EEF2FF',
    paddingHorizontal: 12,
    paddingVertical: 6,
    borderRadius: 8,
  },
  categoryText: {
    fontSize: 12,
    color: Colors.primary,
    fontWeight: '600',
    textTransform: 'capitalize',
  },
  actions: {
    flexDirection: 'row',
    gap: 12,
    marginBottom: 24,
  },
  actionButton: {
    flex: 1,
    backgroundColor: Colors.white,
    borderRadius: 12,
    padding: 16,
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    gap: 8,
    borderWidth: 1,
    borderColor: Colors.border,
  },
  actionButtonActive: {
    backgroundColor: '#FEF2F2',
    borderColor: Colors.error,
  },
  actionText: {
    fontSize: 14,
    fontWeight: '600',
    color: Colors.black,
  },
  actionTextActive: {
    color: Colors.error,
  },
  infoCard: {
    backgroundColor: '#EEF2FF',
    borderRadius: 12,
    padding: 16,
    flexDirection: 'row',
    alignItems: 'center',
    gap: 12,
  },
  infoText: {
    flex: 1,
    fontSize: 14,
    color: Colors.primary,
    lineHeight: 20,
  },
  emptyContainer: {
    alignItems: 'center',
    paddingTop: 60,
    paddingHorizontal: 24,
  },
  emptyIcon: {
    fontSize: 64,
    marginBottom: 16,
  },
  emptyText: {
    fontSize: 18,
    fontWeight: '600',
    color: Colors.black,
    marginBottom: 8,
  },
  emptySubtext: {
    fontSize: 14,
    color: Colors.gray,
  },
});
