import express from 'express';
import { authMiddleware } from '../middleware/auth.js';
import prisma from '../utils/prisma.js';

const router = express.Router();

// Get all favorites for user
router.get('/', authMiddleware, async (req, res) => {
  try {
    const favorites = await prisma.favorite.findMany({
      where: { userId: req.userId },
      orderBy: { savedAt: 'desc' },
    });

    res.json(favorites);
  } catch (error) {
    console.error('Get favorites error:', error);
    res.status(500).json({ error: 'Failed to fetch favorites' });
  }
});

// Add quote to favorites
router.post('/', authMiddleware, async (req, res) => {
  try {
    const { quoteText, author, category } = req.body;

    if (!quoteText || !author) {
      return res.status(400).json({ error: 'Quote text and author are required' });
    }

    // Check if already favorited
    const existing = await prisma.favorite.findFirst({
      where: {
        userId: req.userId,
        quoteText,
        author,
      },
    });

    if (existing) {
      return res.status(400).json({ error: 'Quote already in favorites' });
    }

    const favorite = await prisma.favorite.create({
      data: {
        userId: req.userId,
        quoteText,
        author,
        category: category || null,
      },
    });

    res.status(201).json(favorite);
  } catch (error) {
    console.error('Add favorite error:', error);
    res.status(500).json({ error: 'Failed to add favorite' });
  }
});

// Delete favorite
router.delete('/:id', authMiddleware, async (req, res) => {
  try {
    const { id } = req.params;

    // Check ownership
    const favorite = await prisma.favorite.findUnique({
      where: { id },
    });

    if (!favorite) {
      return res.status(404).json({ error: 'Favorite not found' });
    }

    if (favorite.userId !== req.userId) {
      return res.status(403).json({ error: 'Not authorized' });
    }

    await prisma.favorite.delete({
      where: { id },
    });

    res.json({ message: 'Favorite deleted successfully' });
  } catch (error) {
    console.error('Delete favorite error:', error);
    res.status(500).json({ error: 'Failed to delete favorite' });
  }
});

export default router;
