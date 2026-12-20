import {bindFile} from './workbench.mjs';

const manifest = {
  url:'https://example.org/hits.csv',
  sha256:'12c102036c8ac09758702582fcf43c92ea7a1444eeb4ffb2a495c839250b63a4',
  maxBytes:128
};
const replay = new TextEncoder().encode('day,hits\nMon,3\nTue,7\n');
const read = bindFile(manifest, {replay});
const {mode, size, text} = await read();
console.log({mode, size, newlines:text.split('\n').length - 1});
