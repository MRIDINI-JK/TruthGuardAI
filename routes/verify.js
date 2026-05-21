// routes/verify.js

import express from "express";
import { extractClaims } from "../services/extractor.js";
import { retrieveEvidence } from "../services/retriever.js";
import { verifyClaim } from "../services/verifier.js";
import { getVerdict } from "../services/scorer.js";

const router = express.Router();

router.post("/", async (req, res) => {
  try {
    const { answer } = req.body;

    // STEP 1 → Extract claims
    const claims = await extractClaims(answer);

    const results = [];

    // STEP 2 → Verify each claim
    for (const claim of claims) {

      // Search evidence
      const evidenceResults = await retrieveEvidence(claim);

      let bestScore = 0;
      let bestEvidence = "";

      // Compare all evidence
      for (const ev of evidenceResults) {
        const score = await verifyClaim(claim, ev.content);

        if (score > bestScore) {
          bestScore = score;
          bestEvidence = ev.content;
        }
      }

      results.push({
        claim,
        confidence: bestScore,
        verdict: getVerdict(bestScore),
        evidence: bestEvidence,
      });
    }

    res.json(results);

  } catch (error) {
    console.error(error);
    res.status(500).json({
      error: "Verification failed",
    });
  }
});

export default router;