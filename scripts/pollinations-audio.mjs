#!/usr/bin/env node
// Project-local speech/transcription adapter for Pollinations.ai, paid from the user's pollen balance.
// The key is a network secret for *.pollinations.ai (Authorization: Bearer) that the proxy adds;
// this script never reads or prints a key. One request per call, no retries, a receipt per output.
//
//   speech:     --text narration.txt --output narration.mp3 [--model tts-1-hd] [--voice fable] --allow-network
//   transcribe: --audio narration.mp3 --output words.json [--model whisper-1] --allow-network
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';

// Node's fetch ignores HTTPS_PROXY unless NODE_USE_ENV_PROXY=1; without the proxy no key is sent (401).
if ((process.env.HTTPS_PROXY || process.env.https_proxy) && process.env.NODE_USE_ENV_PROXY !== '1') {
  const r = spawnSync(process.execPath, ['--no-warnings', ...process.execArgv, fileURLToPath(import.meta.url), ...process.argv.slice(2)], {stdio: 'inherit', env: {...process.env, NODE_USE_ENV_PROXY: '1'}});
  process.exit(r.status ?? 1);
}

const BASE = 'https://gen.pollinations.ai/v1/audio/';
const [kind, ...args] = process.argv.slice(2);
const value = flag => { const i = args.indexOf(flag); const v = args[i + 1]; return i >= 0 && v && !v.startsWith('--') ? v : undefined; };
const required = flag => { const v = value(flag); if (!v) throw new Error(`Required ${flag}`); return v; };
const sha = bytes => crypto.createHash('sha256').update(bytes).digest('hex');

async function main() {
  if (!['speech', 'transcribe'].includes(kind)) throw new Error('Use speech or transcribe');
  if (!args.includes('--allow-network')) throw new Error('Network disabled; require explicit --allow-network after user authorization');
  const output = path.resolve(required('--output')), receipt = `${output}.request.json`;
  if (fs.existsSync(output) || fs.existsSync(receipt)) throw new Error('Output or prior request receipt exists; inspect it before any retry');
  const model = value('--model') || (kind === 'speech' ? 'tts-1-hd' : 'whisper-1');
  if (!/^[a-zA-Z0-9._/-]+$/.test(model)) throw new Error('Invalid model ID');
  let request, record;
  if (kind === 'speech') {
    if (!/\.mp3$/i.test(output)) throw new Error('Speech output must be .mp3');
    const text = fs.readFileSync(required('--text'), 'utf8').trim(); if (!text) throw new Error('Text file is empty');
    const voice = value('--voice') || 'fable'; if (!/^[a-zA-Z0-9_-]+$/.test(voice)) throw new Error('Invalid voice');
    request = {url: BASE + 'speech', init: {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({model, voice, input: text, response_format: 'mp3'})}};
    record = {kind, model, voice, text_sha256: sha(text)};
  } else {
    if (!/\.json$/i.test(output)) throw new Error('Transcription output must be .json');
    const audio = path.resolve(required('--audio')), bytes = fs.readFileSync(audio);
    const form = new FormData();
    form.append('file', new Blob([bytes]), path.basename(audio));
    form.append('model', model);
    form.append('response_format', 'verbose_json');
    form.append('timestamp_granularities[]', 'word');
    form.append('timestamp_granularities[]', 'segment');
    request = {url: BASE + 'transcriptions', init: {method: 'POST', body: form}};
    record = {kind, model, audio, audio_sha256: sha(bytes)};
  }
  fs.mkdirSync(path.dirname(output), {recursive: true});
  Object.assign(record, {provider: 'pollinations', endpoint: request.url, requested_at: new Date().toISOString(), request_id: crypto.randomUUID(), status: 'submitted_or_unknown', warning: 'One request only; inspect Pollinations usage before retrying'});
  fs.writeFileSync(receipt, JSON.stringify(record, null, 2), {flag: 'wx'});
  try {
    const response = await fetch(request.url, {...request.init, signal: AbortSignal.timeout(300000)});
    if (!response.ok) throw new Error(`Provider HTTP ${response.status}; response body deliberately omitted`);
    const bytes = Buffer.from(await response.arrayBuffer());
    if (kind === 'speech') {
      const type = (response.headers.get('content-type') || '').split(';')[0].trim();
      if (!type.startsWith('audio/')) throw new Error(`Expected audio, got ${type || 'no content type'}`);
      record.content_type = type;
    } else JSON.parse(bytes.toString('utf8'));
    fs.writeFileSync(output, bytes, {flag: 'wx'});
    Object.assign(record, {status: 'complete', output, bytes: bytes.length, sha256: sha(bytes)});
  } catch (e) { record.status = 'failed_or_unknown'; record.error = e.message; throw e; }
  finally { fs.writeFileSync(receipt, JSON.stringify(record, null, 2)); }
  console.log(JSON.stringify({output, receipt}));
}
main().catch(e => { console.error(e.message); process.exitCode = 1; });
