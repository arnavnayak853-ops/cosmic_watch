const express = require("express");
const axios = require("axios");
const cors = require("cors");
require("dotenv").config();

const app = express();
app.use(cors());
app.use(express.json());

const NASA_API = "https://api.nasa.gov/neo/rest/v1/neo/browse";

function getRisk(distanceKm) {
  if (distanceKm < 750000) return "High";
  if (distanceKm < 2000000) return "Moderate";
  return "Low";
}

app.get("/api/asteroids", async (req, res) => {
  try {
    const response = await axios.get(NASA_API, {
      params: { api_key: process.env.NASA_API_KEY }
    });

    const asteroids = response.data.near_earth_objects.slice(0, 5).map(obj => {
      const approach = obj.close_approach_data[0];
      const distance = parseFloat(approach.miss_distance.kilometers);

      return {
        name: obj.name,
        distance_km: distance,
        approach_date: approach.close_approach_date,
        velocity_km_s: approach.relative_velocity.kilometers_per_second,
        risk: getRisk(distance)
      };
    });

    res.json({ success: true, asteroids });
  } catch (err) {
    res.status(500).json({ success: false, message: "NASA API error" });
  }
});

const PORT = process.env.PORT || 5000;
app.listen(PORT, () => {
  console.log(`🚀 Backend running on http://localhost:${PORT}`);
});