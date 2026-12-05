// MOCK. Ayush's real model replaces this later. Same function name and return shape.
const WORDS = ['water', 'pain', 'doctor', 'medicine', 'help', 'food'];

export async function getTopGuesses() {
  await new Promise((r) => setTimeout(r, 400)); // pretend the model takes a moment
  const picks = [...WORDS].sort(() => Math.random() - 0.5).slice(0, 3);
  return {
    notSure: false,
    guesses: [
      { word: picks[0], confidence: 0.7 },
      { word: picks[1], confidence: 0.2 },
      { word: picks[2], confidence: 0.1 },
    ],
  };
}
