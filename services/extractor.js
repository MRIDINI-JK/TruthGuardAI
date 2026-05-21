// services/extractor.js

import { HfInference } from "@huggingface/inference";

const hf = new HfInference(process.env.HF_TOKEN);

export async function extractClaims(text) {
  const prompt = `
Extract ONLY factual claims from the text.

Rules:
- Include only verifiable statements
- Ignore opinions
- Ignore recommendations
- Ignore conversational text

Return ONLY a JSON array.

Text:
${text}
`;

  const response = await hf.textGeneration({
    model: "mistralai/Mistral-7B-Instruct-v0.2",
    inputs: prompt,
    parameters: {
      max_new_tokens: 200,
    },
  });

  try {
    return JSON.parse(response.generated_text);
  } catch {
    return [];
  }
}