// services/retriever.js

import { TavilyClient } from "@tavily/core";

const tavily = new TavilyClient({
  apiKey: process.env.TAVILY_API_KEY,
});

export async function retrieveEvidence(claim) {
  const response = await tavily.search(claim, {
    searchDepth: "advanced",
    maxResults: 3,
  });

  return response.results.map((item) => ({
    title: item.title,
    content: item.content,
    url: item.url,
  }));
}