// The two faces as small square pictures (8 x 8 pixels), taken from the same skins: node faces.js, after bundling (see shot.sh).
import { skin } from './people.js'
import { writeFileSync } from 'node:fs'
for (const who of ['ali', 'mehrshad']) {
  const px = skin(who), at = (u, v) => { const i = (v * 64 + u) * 4; return px[i + 3] ? '#' + [...px.slice(i, i + 3)].map((c) => c.toString(16).padStart(2, '0')).join('') : null }
  let s = ''
  for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) s += `<path fill="${at(40 + x, 8 + y) || at(8 + x, 8 + y)}" d="M${x} ${y}h1v1h-1z"/>`
  writeFileSync(`${process.argv[2]}/face-${who}.svg`, `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8" shape-rendering="crispEdges">${s}</svg>`)
}
