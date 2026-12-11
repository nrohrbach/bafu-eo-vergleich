//VERSION=3
// Dominant Leaf Type: 1 = Laub (hellgrün), 2 = Nadel (dunkelgrün), 0 = keine Bäume
function setup() {
  return { input: ["DLT", "dataMask"], output: { bands: 4 } };
}
function evaluatePixel(s) {
  if (s.dataMask === 0 || (s.DLT !== 1 && s.DLT !== 2)) return [0, 0, 0, 0];
  return s.DLT === 1 ? [0.55, 0.76, 0.29, 1] : [0.0, 0.35, 0.2, 1];
}
