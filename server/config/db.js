const mongoose = require("mongoose");

let cachedPromise = null;

/**
 * Connects to MongoDB Atlas, caching the connection promise across serverless invocations.
 */
const connectDB = async () => {
  if (mongoose.connection.readyState === 1) {
    return mongoose.connection;
  }

  if (!process.env.MONGO_URI) {
    throw new Error("MONGO_URI environment variable is not defined");
  }

  if (!cachedPromise) {
    cachedPromise = mongoose.connect(process.env.MONGO_URI).catch((error) => {
      cachedPromise = null;
      throw error;
    });
  }

  try {
    await cachedPromise;
    return mongoose.connection;
  } catch (error) {
    console.error("❌ MongoDB Connection Failed:", error.message);
    if (!process.env.VERCEL) {
      process.exit(1);
    }
    throw error;
  }
};

module.exports = connectDB;