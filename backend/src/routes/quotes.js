import express from 'express';
import { authMiddleware } from '../middleware/auth.js';
import prisma from '../utils/prisma.js';
import { getPersonalizedQuote, getTodayDate, QUOTE_CATEGORIES } from '../services/quoteService.js';

const router = express.Router();

// Get today's quote for the user
router.get('/today', authMiddleware, async (req, res) => {
  try {
    const user = await prisma.user.findUnique({
      where: { id: req.userId },
    });

    if (!user) {
      return res.status(404).json({ error: 'User not found' });
    }

    const today = getTodayDate();

    // Check if user already has a quote for today
    if (user.lastQuoteDate === today && user.lastQuoteText) {
      return res.json({
        quote: user.lastQuoteText,
        author: user.lastQuoteAuthor,
        category: user.lastQuoteCategory,
        date: today,
        cached: true,
      });
    }

    // Generate new quote for today
    const quoteData = await getPersonalizedQuote(user.preferences);

    // Save the quote to user's record
    await prisma.user.update({
      where: { id: req.userId },
      data: {
        lastQuoteDate: today,
        lastQuoteText: quoteData.quote,
        lastQuoteAuthor: quoteData.author,
        lastQuoteCategory: quoteData.category || 'general',
      },
    });

    res.json({
      quote: quoteData.quote,
      author: quoteData.author,
      category: quoteData.category || 'general',
      date: today,
      cached: false,
    });
  } catch (error) {
    console.error('Get today quote error:', error);
    res.status(500).json({ error: 'Failed to fetch today\'s quote' });
  }
});

// Get available quote categories
router.get('/categories', authMiddleware, (req, res) => {
  res.json({ categories: QUOTE_CATEGORIES });
});

export default router;
