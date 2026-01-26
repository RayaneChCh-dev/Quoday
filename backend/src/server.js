import express from 'express';
import cors from 'cors';
import dotenv from 'dotenv';
import authRoutes from './routes/auth.js';
import userRoutes from './routes/user.js';
import quotesRoutes from './routes/quotes.js';
import favoritesRoutes from './routes/favorites.js';
import { startDailyQuoteCron, triggerDailyQuoteJob } from './services/cronService.js';
import { authMiddleware } from './middleware/auth.js';

dotenv.config();

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());

// Health check
app.get('/', (req, res) => {
  res.json({
    message: 'Quoday API Server',
    version: '1.0.0',
    status: 'running',
  });
});

app.get('/health', (req, res) => {
  res.json({ status: 'healthy' });
});

// Routes
app.use('/auth', authRoutes);
app.use('/user', userRoutes);
app.use('/quotes', quotesRoutes);
app.use('/favorites', favoritesRoutes);

// Manual trigger endpoint for testing (protected)
app.post('/admin/trigger-daily-quote', authMiddleware, async (req, res) => {
  try {
    const result = await triggerDailyQuoteJob();
    res.json(result);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Error handling middleware
app.use((err, req, res, next) => {
  console.error('Server error:', err);
  res.status(500).json({
    error: 'Internal server error',
    message: process.env.NODE_ENV === 'development' ? err.message : undefined,
  });
});

// 404 handler
app.use((req, res) => {
  res.status(404).json({ error: 'Route not found' });
});

// Start server
app.listen(PORT, () => {
  console.log(`🚀 Server running on http://localhost:${PORT}`);
  console.log(`📝 Environment: ${process.env.NODE_ENV || 'development'}`);

  // Start cron job
  startDailyQuoteCron();
});

export default app;
