import express from 'express';
import { authMiddleware } from '../middleware/auth.js';
import prisma from '../utils/prisma.js';

const router = express.Router();

// Get user profile
router.get('/profile', authMiddleware, async (req, res) => {
  try {
    const user = await prisma.user.findUnique({
      where: { id: req.userId },
      select: {
        id: true,
        email: true,
        firstName: true,
        lastName: true,
        preferences: true,
        notificationTime: true,
        notificationsOn: true,
        expoPushToken: true,
        createdAt: true,
      },
    });

    if (!user) {
      return res.status(404).json({ error: 'User not found' });
    }

    res.json(user);
  } catch (error) {
    console.error('Get profile error:', error);
    res.status(500).json({ error: 'Failed to fetch profile' });
  }
});

// Update user profile (name)
router.patch('/profile', authMiddleware, async (req, res) => {
  try {
    const { firstName, lastName } = req.body;

    const updatedUser = await prisma.user.update({
      where: { id: req.userId },
      data: {
        ...(firstName && { firstName }),
        ...(lastName && { lastName }),
      },
      select: {
        id: true,
        email: true,
        firstName: true,
        lastName: true,
        preferences: true,
        notificationTime: true,
        notificationsOn: true,
      },
    });

    res.json(updatedUser);
  } catch (error) {
    console.error('Update profile error:', error);
    res.status(500).json({ error: 'Failed to update profile' });
  }
});

// Update preferences
router.patch('/preferences', authMiddleware, async (req, res) => {
  try {
    const { preferences } = req.body;

    if (!Array.isArray(preferences)) {
      return res.status(400).json({ error: 'Preferences must be an array' });
    }

    const updatedUser = await prisma.user.update({
      where: { id: req.userId },
      data: { preferences },
      select: {
        id: true,
        preferences: true,
      },
    });

    res.json(updatedUser);
  } catch (error) {
    console.error('Update preferences error:', error);
    res.status(500).json({ error: 'Failed to update preferences' });
  }
});

// Update notification settings
router.patch('/notifications', authMiddleware, async (req, res) => {
  try {
    const { expoPushToken, notificationTime, notificationsOn } = req.body;

    const updateData = {};
    if (expoPushToken !== undefined) updateData.expoPushToken = expoPushToken;
    if (notificationTime !== undefined) updateData.notificationTime = notificationTime;
    if (notificationsOn !== undefined) updateData.notificationsOn = notificationsOn;

    const updatedUser = await prisma.user.update({
      where: { id: req.userId },
      data: updateData,
      select: {
        id: true,
        expoPushToken: true,
        notificationTime: true,
        notificationsOn: true,
      },
    });

    res.json(updatedUser);
  } catch (error) {
    console.error('Update notifications error:', error);
    res.status(500).json({ error: 'Failed to update notification settings' });
  }
});

export default router;
