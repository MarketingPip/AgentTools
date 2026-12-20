import {replay, csv} from './adapter.mjs';
for (const [scenario, input] of [['valid',csv], ['tampered',csv.replace('7','8')]]) {
  const log = data => console.log(JSON.stringify({scenario, ...data}));
  log(await replay(input,log));
}
