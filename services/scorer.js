// services/scorer.js

export function getVerdict(score) {
  if (score > 0.75) {
    return "LIKELY TRUE";
  }

  if (score > 0.45) {
    return "PARTIALLY TRUE";
  }

  return "LIKELY FALSE";
}