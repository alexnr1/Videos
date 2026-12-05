#!/usr/bin/env node
// Project-local image adapter for Pollinations.ai (replaces the skill's Gemini image route).
// The Pollinations API key is a network secret on the "Videos" environment for *.pollinations.ai
// (Authorization: Bearer); the proxy adds it, so this script never reads or prints a key.
// One request per call, no automatic retries, a receipt next to every output.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';

// Node's built-in fetch ignores HTTPS_PROXY unless NODE_USE_ENV_PROXY=1. Without the proxy the
// key is never added and Pollinations answers 401, so re-run once with proxy support switched on.
if ((process.env.HTTPS_PROXY || process.env.https_proxy) && process.env.NODE_USE_ENV_PROXY !== '1') {
  const r = spawnSync(process.execPath, ['--no-warnings', ...process.execArgv, fileURLToPath(import.meta.url), ...process.argv.slice(2)], {stdio: 'inherit', env: {...process.env, NODE_USE_ENV_PROXY: '1'}});
  process.exit(r.status ?? 1);
}

const ENDPOINT = 'https://gen.pollinations.ai/image/';
const args = process.argv.slice(2);
const has = flag => args.includes(flag);
const value = flag => { const i = args.indexOf(flag); const v = args[i + 1]; return i >= 0 && v && !v.startsWith('--') ? v : undefined; };
const required = flag => { const v = value(flag); if (!v) throw new Error(`Required ${flag}`); return v; };
const int = (flag, min, max) => { const v = value(flag); if (v === undefined) return undefined; const n = Number(v); if (!Number.isInteger(n) || n < min || n > max) throw new Error(`${flag} must be an integer ${min}-${max}`); return n; };

const USAGE = `Usage: node scripts/pollinations-image.mjs --prompt scene-prompt.txt --output scene.jpg --allow-network
  [--model flux] [--width 1920] [--height 1080] [--seed 42] [--enhance]`;

async function main() {
  if (has('--help') || has('-h')) { console.log(USAGE); return; }
  if (has('--reference')) throw new Error('--reference is not supported by the flux route; use a Pollinations model with image input or another tool');
  if (!has('--allow-network')) throw new Error('Network disabled; require explicit --allow-network after user authorization');
  const model = value('--model') || 'flux'; if (!/^[a-zA-Z0-9._/-]+$/.test(model)) throw new Error('Invalid model ID');
  const output = path.resolve(required('--output')), receipt = `${output}.request.json`;
  if (!/\.(jpe?g|png)$/i.test(output)) throw new Error('Output must end in .jpg, .jpeg or .png');
  if (fs.existsSync(output) || fs.existsSync(receipt)) throw new Error('Output or prior request receipt exists; inspect it before any retry');
  const prompt = fs.readFileSync(required('--prompt'), 'utf8').trim(); if (!prompt) throw new Error('Prompt file is empty');

  const params = new URLSearchParams({model, nologo: 'true', private: 'true'});
  for (const [flag, min, max] of [['--width', 64, 4096], ['--height', 64, 4096], ['--seed', 0, 2 ** 31 - 1]]) {
    const n = int(flag, min, max); if (n !== undefined) params.set(flag.slice(2), String(n));
  }
  if (has('--enhance')) params.set('enhance', 'true');
  const url = `${ENDPOINT}${encodeURIComponent(prompt)}?${params}`;

  fs.mkdirSync(path.dirname(output), {recursive: true});
  const record = {provider: 'pollinations', endpoint: ENDPOINT, model, params: Object.fromEntries(params), prompt_sha256: crypto.createHash('sha256').update(prompt).digest('hex'), requested_at: new Date().toISOString(), request_id: crypto.randomUUID(), status: 'submitted_or_unknown', warning: 'One request only; inspect Pollinations usage before retrying'};
  fs.writeFileSync(receipt, JSON.stringify(record, null, 2), {flag: 'wx'});
  try {
    const response = await fetch(url, {headers: {Accept: 'image/*'}, signal: AbortSignal.timeout(180000)});
    if (!response.ok) throw new Error(`Provider HTTP ${response.status}; response body deliberately omitted`);
    const type = (response.headers.get('content-type') || '').split(';')[0].trim();
    if (!type.startsWith('image/')) throw new Error(`Expected an image, got ${type || 'no content type'}`);
    const bytes = Buffer.from(await response.arrayBuffer());
    const native = {'image/png': '.png', 'image/jpeg': '.jpg', 'image/webp': '.webp'}[type];
    if (!native) throw new Error(`Unsupported image type ${type}`);
    // Keep the paid image: save under its native extension if the requested one differs.
    const saved = (native === '.jpg' ? /\.jpe?g$/i : new RegExp(`\\${native}$`, 'i')).test(output) ? output : output.replace(/\.[^.]+$/, native);
    fs.writeFileSync(saved, bytes, {flag: 'wx'});
    Object.assign(record, {status: 'complete', output: saved, content_type: type, bytes: bytes.length, sha256: crypto.createHash('sha256').update(bytes).digest('hex')});
    if (saved !== output) record.note = `Saved as native ${type} at ${saved}`;
  } catch (e) { record.status = 'failed_or_unknown'; record.error = e.message; throw e; }
  finally { fs.writeFileSync(receipt, JSON.stringify(record, null, 2)); }
  console.log(JSON.stringify({output: record.output, receipt, content_type: record.content_type}));
}
main().catch(e => { console.error(e.message); process.exitCode = 1; });
