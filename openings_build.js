// reads the Lichess chess-openings TSV files (eco, name, pgn) and writes window.OPENINGS
const fs = require('fs');
const lib = require(require('path').resolve('www/chess.min.js'));
const Chess = lib.Chess || lib;
const list = [], pos = {};
const key = fen => fen.split(' ').slice(0, 3).join(' ');
for (const row of fs.readFileSync(process.argv[2], 'utf8').split('\n')) {
  const [eco, name, pgn] = row.trim().split('\t');
  if (!pgn || eco === 'eco') continue;
  const g = new Chess(), moves = pgn.split(/\s+/).filter(x => !/^\d+\./.test(x));
  let ok = true;
  for (const san of moves) {
    if (!g.move(san)) { ok = false; break; }
    if (pos[key(g.fen())] === undefined) pos[key(g.fen())] = -1;
  }
  if (!ok) continue;
  pos[key(g.fen())] = list.length;
  list.push([eco, name, moves.join(' ')]);
}
if (list.length < Number(process.env.MIN || 3000)) { console.error('too few openings: ' + list.length); process.exit(1); }
process.stdout.write('window.OPENINGS=' + JSON.stringify({ list, pos }) + ';');
console.error('openings: ' + list.length);
