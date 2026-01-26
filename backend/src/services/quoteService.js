import axios from 'axios';

const API_NINJAS_BASE_URL = 'https://api.api-ninjas.com';
const API_KEY = process.env.API_NINJAS_KEY;

// Available categories
export const QUOTE_CATEGORIES = [
  'inspirational',
  'motivational',
  'life',
  'funny',
  'love',
  'success',
  'wisdom',
  'happiness',
  'friendship',
  'leadership',
  'courage',
  'change',
  'sports',
  'management',
];

/**
 * Get a random quote from a specific category (v1 API)
 */
export const getQuoteByCategory = async (category) => {
  try {
    const response = await axios.get(
      `${API_NINJAS_BASE_URL}/v1/quotes`,
      {
        params: { category, limit: 1 },
        headers: { 'X-Api-Key': API_KEY },
      }
    );

    if (response.data && response.data.length > 0) {
      return response.data[0];
    }

    return null;
  } catch (error) {
    console.error('Error fetching quote by category:', error.message);
    throw error;
  }
};

/**
 * Get the global quote of the day (v2 API - same for everyone)
 */
export const getQuoteOfTheDay = async () => {
  try {
    const response = await axios.get(
      `${API_NINJAS_BASE_URL}/v2/quoteoftheday`,
      {
        headers: { 'X-Api-Key': API_KEY },
      }
    );

    if (response.data && response.data.quote) {
      return {
        quote: response.data.quote,
        author: response.data.author,
        category: response.data.category || 'general',
      };
    }

    return null;
  } catch (error) {
    console.error('Error fetching quote of the day:', error.message);
    throw error;
  }
};

/**
 * Get a personalized quote for a user based on their preferences
 */
export const getPersonalizedQuote = async (preferences) => {
  try {
    // If user has preferences, pick a random category from their list
    if (preferences && preferences.length > 0) {
      const randomCategory = preferences[Math.floor(Math.random() * preferences.length)];
      const quote = await getQuoteByCategory(randomCategory);

      if (quote) {
        return quote;
      }
    }

    // Fallback to quote of the day
    return await getQuoteOfTheDay();
  } catch (error) {
    console.error('Error getting personalized quote:', error);
    // Last fallback - try quote of the day
    try {
      return await getQuoteOfTheDay();
    } catch (fallbackError) {
      // Return a hardcoded quote if all else fails
      return {
        quote: 'The only way to do great work is to love what you do.',
        author: 'Steve Jobs',
        category: 'inspirational',
      };
    }
  }
};

/**
 * Get today's date in YYYY-MM-DD format
 */
export const getTodayDate = () => {
  const today = new Date();
  return today.toISOString().split('T')[0];
};
