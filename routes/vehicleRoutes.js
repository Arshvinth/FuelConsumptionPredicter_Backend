import express from "express";
import { recommendVehicles } from "../controllers/vehicleController.js";

const router = express.Router();

router.post("/recommend", recommendVehicles);

export default router;
