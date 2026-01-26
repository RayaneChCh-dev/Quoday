import cron from 'node-cron';
import prisma from '../utils/prisma.js';
import { getPersonalizedQuote, getTodayDate } from '../services/quoteService.js';
import { sendBatchPushNotifications } from '../services/notificationService.js';

/**
 * Daily cron job to send quotes to all users
 * Runs every day at 00:05 UTC
 */
export const startDailyQuoteCron = () => {
  // Run at 00:05 UTC every day
  cron.schedule('5 0 * * *', async () => {
    console.log('🔔 Running daily quote cron job...');

    try {
      const today = getTodayDate();

      // Get all users with notifications enabled and push tokens
      const users = await prisma.user.findMany({
        where: {
          notificationsOn: true,
          expoPushToken: { not: null },
        },
      });

      console.log(`Found ${users.length} users to send quotes to`);

      const notifications = [];

      for (const user of users) {
        try {
          // Get personalized quote for this user
          const quoteData = await getPersonalizedQuote(user.preferences);

          // Update user's last quote
          await prisma.user.update({
            where: { id: user.id },
            data: {
              lastQuoteDate: today,
              lastQuoteText: quoteData.quote,
              lastQuoteAuthor: quoteData.author,
              lastQuoteCategory: quoteData.category || 'general',
            },
          });

          // Prepare notification
          notifications.push({
            to: user.expoPushToken,
            sound: 'default',
            title: '✨ Your Daily Quote',
            body: `"${quoteData.quote}" - ${quoteData.author}`,
            data: {
              quote: quoteData.quote,
              author: quoteData.author,
              category: quoteData.category,
            },
            priority: 'high',
          });

          // Add small delay to avoid rate limiting
          await new Promise(resolve => setTimeout(resolve, 100));
        } catch (error) {
          console.error(`Error processing quote for user ${user.id}:`, error);
        }
      }

      // Send all notifications in batch
      if (notifications.length > 0) {
        const results = await sendBatchPushNotifications(notifications);
        console.log(`✅ Sent ${results.length} notifications`);
      }

      console.log('Daily quote cron job completed');
    } catch (error) {
      console.error('Error in daily quote cron:', error);
    }
  });

  console.log('✅ Daily quote cron job scheduled (00:05 UTC daily)');
};

/**
 * Manual trigger for testing (optional)
 */
export const triggerDailyQuoteJob = async () => {
  console.log('🧪 Manually triggering daily quote job...');

  try {
    const today = getTodayDate();

    const users = await prisma.user.findMany({
      where: {
        notificationsOn: true,
        expoPushToken: { not: null },
      },
    });

    console.log(`Found ${users.length} users`);

    const notifications = [];

    for (const user of users) {
      const quoteData = await getPersonalizedQuote(user.preferences);

      await prisma.user.update({
        where: { id: user.id },
        data: {
          lastQuoteDate: today,
          lastQuoteText: quoteData.quote,
          lastQuoteAuthor: quoteData.author,
          lastQuoteCategory: quoteData.category || 'general',
        },
      });

      notifications.push({
        to: user.expoPushToken,
        sound: 'default',
        title: '✨ Your Daily Quote',
        body: `"${quoteData.quote}" - ${quoteData.author}`,
        data: {
          quote: quoteData.quote,
          author: quoteData.author,
          category: quoteData.category,
        },
        priority: 'high',
      });

      await new Promise(resolve => setTimeout(resolve, 100));
    }

    if (notifications.length > 0) {
      const results = await sendBatchPushNotifications(notifications);
      console.log(`✅ Sent ${results.length} notifications`);
      return { success: true, count: results.length };
    }

    return { success: true, count: 0 };
  } catch (error) {
    console.error('Error triggering manual job:', error);
    return { success: false, error: error.message };
  }
};
