"""Compare isolated speech, evaluated Portrait mouth controls and the delivered audio."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import numpy as np

from acting_score import MOUTH, cue_track

RATE = 8000


def lines(job):
    for i, shot in enumerate(job['shots']):
        for actor in shot['actors']:
            if not actor['speaking']:
                if actor.get('dialogue'):
                    raise ValueError('Declare an actor with dialogue as speaking')
                continue
            records = actor.get('dialogue')
            if not isinstance(records, list) or not records:
                raise ValueError('Supply isolated recorded lines for '+actor['face'])
            for line in records:
                if (type(line.get('first')) is not int or
                        not shot['first'] <= line['first'] <= shot['last'] or
                        line.get('recognizer','pocketSphinx') not in ('pocketSphinx','phonetic') or
                        not isinstance(line.get('wav'),str) or
                        Path(line['wav']).suffix.lower() != '.wav' or
                        line['wav'] not in job.get('dependencies',[])):
                    raise ValueError('Pin the line WAV in dependencies and check its shot offset and recognizer')
                yield i, actor, line


def locate():
    exe = os.environ.get('RHUBARB_EXE') or shutil.which('rhubarb')
    if not exe:
        home = Path.home()/'AppData/Local/CodexVideoTools/zelva-integrations/capture-models'
        exe = next(home.glob('Rhubarb*/rhubarb.exe'), None)
    if not exe:
        raise ValueError('Set RHUBARB_EXE to the trusted local Rhubarb executable')
    return Path(exe).resolve(strict=True)


def recognize(exe, wav, mode):
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)/'speech.json'
        subprocess.run([exe,'-f','json','-o',out,'--quiet','-r',mode,wav],
                       check=True, timeout=600)
        return json.loads(out.read_bytes())['mouthCues']


def pcm(ffmpeg, source):
    data = subprocess.check_output([ffmpeg,'-v','error','-xerror','-nostdin','-i',source,
                                    '-map','0:a:0','-ac','1','-ar',str(RATE),'-f','f32le','-'])
    samples = np.frombuffer(data, dtype='<f4')
    if not len(samples) or not np.isfinite(samples).all() or np.max(np.abs(samples)) < .001:
        raise ValueError('Empty, silent or invalid dialogue audio')
    return samples


def performance(cues, tracks, first, last, offset, fps, seconds):
    if not cues or abs(cues[-1]['end']-seconds) > .025 or offset+seconds*fps > last+1+.01:
        raise ValueError('Dialogue duration does not fit the declared range')
    target = cue_track(cues, fps, offset, last)
    if not target or max(v['jawOpen'] for v in target.values()) < .09:
        raise ValueError('No usable speech detected')
    errors = []
    seals = 0
    for frame, expected in target.items():
        for key, value in expected.items():
            actual = tracks[key][frame-first]
            diff = abs(actual-value)
            if not np.isfinite(actual) or not 0 <= actual <= 1 or diff > .18:
                raise ValueError(f'{key} frame {frame} expected {value:.3f}, measured {actual:.3f}')
            errors.append(diff)
        if expected['press'] > .8:
            seals += 1
            if tracks['jawOpen'][frame-first] > .04 or tracks['press'][frame-first] < .7:
                raise ValueError(f'Missed lip seal at frame {frame}')
        if not any(expected.values()) and tracks['jawOpen'][frame-first] > .06:
            raise ValueError(f'Jaw open in speech pause at frame {frame}')
    if np.mean(errors) > .04:
        raise ValueError('Sustained mouth-shape error')
    return dict(first=offset, last=max(target), seal_frames=seals, samples=len(target),
                max_error=round(max(errors),5), mean_error=round(float(np.mean(errors)),5))


def alignment(voice, mix, offset, fps):
    """Normalized waveform match in successive windows, including near shot boundaries."""
    start = round((offset-1)*RATE/fps)
    radius = RATE//4
    if start+len(voice) > len(mix)+round(RATE/fps):
        raise ValueError('Dialogue extends past the final audio track')
    peaks = []
    power = np.sqrt(np.mean(voice.astype(float)**2))
    for pos in range(0,len(voice),RATE):
        clip = voice[pos:pos+RATE].astype(float)
        if len(clip) < RATE//10 and pos:
            clip = voice[-RATE:].astype(float)
            pos = len(voice)-len(clip)
        clip -= clip.mean()
        if np.sqrt(np.mean(clip**2)) < max(.0001,.08*power):
            continue
        left = max(0,start+pos-radius)
        segment = mix[left:start+pos+len(clip)+radius].astype(float)
        if len(segment) < len(clip):
            raise ValueError('Missing audio window')
        n = len(clip)
        length = 1 << (len(segment)+n-2).bit_length()
        corr = np.fft.irfft(np.fft.rfft(segment,length)*np.fft.rfft(clip[::-1],length),length)
        sums = np.r_[0.,np.cumsum(segment**2)]
        norm = np.sqrt(np.maximum(1e-20,sums[n:]-sums[:-n]))*np.linalg.norm(clip)
        score = corr[n-1:len(segment)]/norm
        best = int(score.argmax())
        lag = (left+best-start-pos)/RATE
        if score[best] < .35 or abs(lag)*fps > 1:
            frame = offset+round(pos*fps/RATE)
            raise ValueError(f'Audio mismatch near frame {frame}, lag {lag*1000:.1f} ms, match {score[best]:.3f}')
        peaks.append((round(lag*1000,3),round(float(score[best]),5)))
    if not peaks:
        raise ValueError('No active dialogue windows')
    return peaks


def audit(job, base, shots, ffmpeg, exe, movie=None):
    mix = pcm(ffmpeg, movie) if movie else None
    previous = {}
    for i, actor, line in lines(job):
        face = actor['face']
        row = shots[i]
        shot = job['shots'][i]
        offset = line['first']
        path = base/line['wav']
        try:
            if offset <= previous.get(face,0):
                raise ValueError('Overlapping or unordered lines for the same face')
            voice = pcm(ffmpeg,path)
            cues = recognize(exe,path,line.get('recognizer','pocketSphinx'))
            report = performance(cues,row['mouth_tracks'][face],shot['first'],shot['last'],
                                 offset,job['fps'],len(voice)/RATE)
            previous[face] = report['last']
            report.update(face=face,wav=line['wav'])
            row.setdefault('dialogue',[]).append(report)
            if mix is not None:
                report['mix_windows_ms_score'] = alignment(voice,mix,offset,job['fps'])
        except ValueError as exc:
            raise ValueError(f'{face}, {line["wav"]} at frame {offset}: {exc}') from exc
