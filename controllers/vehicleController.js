import { spawn } from "child_process";

export const recommendVehicles = (req, res) => {
  const userInput = req.body;

  // Spawn Python process to run AI recommender
  const python = spawn("python", ["./ml/recommend.py", JSON.stringify(userInput)]);

  let dataToSend = "";

  python.stdout.on("data", (data) => {
    dataToSend += data.toString();
  });

  python.stderr.on("data", (err) => {
    console.error("Python Error:", err.toString());
  });

  python.on("close", () => {
    try {
      const vehicles = JSON.parse(dataToSend);
      res.json(vehicles);
    } catch (err) {
      console.error("Parse Error:", err);
      res.status(500).json({ error: "Error parsing model output" });
    }
  });
};
