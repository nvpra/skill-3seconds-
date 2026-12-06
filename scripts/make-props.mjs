import fs from 'node:fs';
import {execFileSync} from 'node:child_process';

const lines = fs.readFileSync('brief.txt', 'utf8').split(/\r?\n/).map(s => s.trim()).filter(Boolean);
if (!lines.length) throw new Error('brief.txt kosong');
const voiceDuration = Number(execFileSync('ffprobe', ['-v','error','-show_entries','format=duration','-of','csv=p=0','public/voice.mp3'], {encoding:'utf8'}).trim());
if (!Number.isFinite(voiceDuration) || voiceDuration <= 0) throw new Error('Durasi voice.mp3 tidak valid');

// Camera-system test: render only the opening five seconds of the current narration.
const duration = Math.min(5, voiceDuration);
const scenes = lines
  .map((caption, index) => ({caption, start: duration*index/lines.length, end: duration*(index+1)/lines.length, angle: index%3}))
  .filter(scene => scene.start < duration);
fs.mkdirSync('public', {recursive:true});
fs.writeFileSync('public/video-props.json', JSON.stringify({scenes, durationSeconds: duration, watermark: process.env.WATERMARK || 'OTAK DUIT'}, null, 2));
console.log('Props siap:', scenes.length, 'scene;', duration.toFixed(2), 'detik (maksimal 5 detik)');
