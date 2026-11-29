export const apiClient = {
  fetchSentiment: async (ticker: string) => fetch(`/api/sentiment/${ticker}`).then(res => res.json()),
  fetchSignals: async () => fetch(`/api/signals`).then(res => res.json())
};
