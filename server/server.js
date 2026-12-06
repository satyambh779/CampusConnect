const express = require("express");
const cors = require("cors");
require("dotenv").config();

const connectDB = require("./config/db");

const userRoutes = require("./routes/userRoutes");
const companyRoutes = require("./routes/companyRoutes");
const jobRoutes = require("./routes/jobroutes");
const applicationRoutes = require("./routes/applicationRoutes");
const autoApplyRoutes = require("./routes/autoApplyRoutes");
const interviewRoutes = require("./routes/interviewRoutes");
const notificationRoutes = require("./routes/notificationRoutes");

const app = express();

// Middleware
app.use(cors());
app.use(express.json());

// Ensure database connection is ready before handling API requests
app.use("/api", async (req, res, next) => {
  try {
    await connectDB();
    next();
  } catch (error) {
    res.status(500).json({ message: "Database connection failed", error: error.message });
  }
});

// Health check route
app.get("/api/health", (req, res) => {
  res.json({ status: "ok", message: "CampusConnect API is running" });
});

// Routes
app.use("/api/users", userRoutes);
app.use("/api/companies", companyRoutes);
app.use("/api/jobs", jobRoutes);
app.use("/api/applications", applicationRoutes);
app.use("/api/auto-apply", autoApplyRoutes);
app.use("/api/interviews", interviewRoutes);
app.use("/api/notifications", notificationRoutes);

const path = require("path");
const fs = require("fs");

// Serve frontend static build if present (Unified Full-Stack Deployment)
const clientDist = path.join(__dirname, "../client/dist");
if (fs.existsSync(clientDist)) {
  app.use(express.static(clientDist));
  app.get(/^(?!\/api).*/, (req, res) => {
    res.sendFile(path.join(clientDist, "index.html"));
  });
} else {
  // Test Route when running API-only
  app.get("/", (req, res) => {
    res.send("🚀 CampusConnect AI-Powered API Running...");
  });
}

// Start Server in non-serverless environments
const PORT = process.env.PORT || 5001;
if (!process.env.VERCEL) {
  connectDB().then(() => {
    app.listen(PORT, () => {
      console.log(`✅ Server running on port ${PORT}`);
    });
  });
}

module.exports = app;
