export const tool = 'guest_sha256';
export const MAX_INPUT_BYTES = 1024;
export const MAX_MESSAGE_BYTES = 8192;
export function validate(name, args) {
  if (name !== tool) throw new Error('UNSUPPORTED_TOOL');
  if (!args || typeof args !== 'object' || Array.isArray(args) ||
      Object.keys(args).length !== 1 || !Object.hasOwn(args, 'text') ||
      typeof args.text !== 'string') throw new Error('INVALID_ARGS');
  const data = Buffer.from(args.text, 'utf8');
  if (data.length > MAX_INPUT_BYTES) throw new Error('INPUT_TOO_LARGE');
  if (data.toString('utf8') !== args.text) throw new Error('INVALID_UTF8');
  return args.text;
}
