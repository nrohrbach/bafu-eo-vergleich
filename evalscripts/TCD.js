//VERSION=3
// Tree Cover Density in Prozent: je dichter, desto dunkler
function setup() {
  return { input: ["TCD", "dataMask"], output: { bands: 4 } };
}
function evaluatePixel(s) {
  if (s.dataMask === 0 || s.TCD <= 0 || s.TCD > 100) return [0, 0, 0, 0];
  const t = s.TCD / 100;
  return [0.8 * (1 - t), 0.9 - 0.6 * t, 0.6 * (1 - t) + 0.1, 1];
}
