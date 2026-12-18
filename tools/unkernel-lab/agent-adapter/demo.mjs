import { dispatchModelCall } from './dispatch.mjs';
const modelCall = { name: 'guest_sha256', arguments: JSON.stringify({ text: 'hello' }) };
console.log(JSON.stringify(await dispatchModelCall(modelCall), null, 2));
