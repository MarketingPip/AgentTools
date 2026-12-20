export const pins = Array.from({length: 4}, (_, row) =>
  Array.from({length: row + 1}, (_, i) => ({x: i - row / 2, row}))).flat();

export function hits(aim) {
  // Arcade rule. Each falling pin can topple its two rear neighbours.
  const fallen = [];
  pins.forEach(({x, row}, i) => {
    const chain = fallen.some(j =>
      pins[j].row === row - 1 && Math.abs(x - pins[j].x) === .5);
    if (Math.abs(x - aim) < .45 || chain) fallen.push(i);
  });
  return fallen;
}
