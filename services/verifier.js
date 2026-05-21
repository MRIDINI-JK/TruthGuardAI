// services/verifier.js

import { HfInference } from "@huggingface/inference";

const hf = new HfInference(process.env.HF_TOKEN);

export async function verifyClaim(claim, evidence) {
  const result = await hf.zeroShotClassification({
    model: "facebook/bart-large-mnli",
    inputs: evidence,
    parameters: {
      candidate_labels: [claim],
    },
  });

  return result.scores[0];
}