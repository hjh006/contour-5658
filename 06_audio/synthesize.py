#!/usr/bin/env python3
"""Contour / original, sample-free sound design. Run with Python 3 and NumPy + SciPy."""
from pathlib import Path
import argparse
import wave
import numpy as np
from scipy.signal import butter, sosfilt

SR, FPS, DURATION = 48000, 24, 14
N = DURATION * SR
SEED = 5658
# Frame numbers are one-based. Each row controls the centre of a glint.
# (frame, left/right [-1,1], brightness, level)
GLINTS = [(125, -.24, 1.00, .92), (142, -.47, 1.07, .86),
          (160, .48, 1.11, .97), (175, .28, 1.03, .89)]
TEST, ZERO = 241, 289
# Mix controls, in dB relative to the designed balance.
LEVELS = dict(intro=0., sweep=0., glints=0., light=0., settle=0.)
MASTER_DB = 5.2
TAU = 2*np.pi


def time_at(frame):
    return (frame-1)/FPS


def ease(x):
    x = np.clip(x, 0, 1)
    return x*x*(3-2*x)


def synth():
    rng = np.random.default_rng(SEED)
    mix = np.zeros((N, 2), dtype=np.float64)

    def layer(name, start, dur, x, pan, gain):
        assert len(x) == round(dur*SR)
        a = round(start*SR)
        b = min(N, a+len(x))
        rad = (1+np.clip(pan, -1, 1))*np.pi/4
        y = gain*10**(LEVELS[name]/20) * x
        mix[a:b, 0] += (y*np.cos(rad))[:b-a]
        mix[a:b, 1] += (y*np.sin(rad))[:b-a]

    def air(name, start, peak, end, bands, pan0, pan1, gain):
        """Continuously crossfade band-limited friction layers under a raised cosine."""
        dur = end-start
        t = np.arange(round(SR*dur))/SR
        u = t/dur
        env = np.sin(np.pi/2 * np.minimum(t/(peak-start), (dur-t)/(end-peak)))**2
        out = np.zeros_like(t)
        for i, (lo, hi, amp) in enumerate(bands):
            filt = butter(3, [lo, hi], fs=SR, btype='bandpass', output='sos')
            y = sosfilt(filt, rng.standard_normal(len(t)+2400))[2400:]
            k = (i+.5)/len(bands)
            weight = np.exp(-.5*((u-k)/.29)**2)
            out += amp * weight * y/np.std(y)
        layer(name, start, dur, out*env, pan0+(pan1-pan0)*ease(u), gain)

    def bloom(name, start, dur, hz, attack, decay, pan, gain, modes, bend=0.):
        """Soft resonances. Each mode has its own ratio, weight and decay length."""
        t = np.arange(round(SR*dur))/SR
        x = np.zeros_like(t)
        for ratio, weight, ring in modes:
            phase = TAU*ratio*hz*(t + bend*.072*(1-np.exp(-t/.072)))
            x += weight*np.sin(phase+rng.uniform(-.26,.26))*np.exp(-t/(ring*decay))
        x *= ease(t/attack) * ease((dur-t)/min(.20, dur*.20))
        layer(name, start, dur, x, pan, gain)

    # I. A restrained, soft-edged arrival. Keep midrange detail for a small speaker.
    felt = [(1,1,1), (2.01,.32,.77), (3.04,.16,.62), (4.84,.045,.43)]
    metal = [(1,1,1), (1.502,.31,.84), (2.583,.14,.56), (3.713,.065,.39)]
    air('intro', .08, .61, 1.81, [(120,370,.59),(460,1150,.47),(1650,4530,.16)], -.46, .07, .064)
    bloom('intro', .08, 1.93, 97.8, .328, .62, -.06, .265, felt, .049)
    bloom('intro', .46, 1.65, 488.9, .105, .47, -.21, .056, metal, .008)
    air('intro', .84, 1.51, 2.78, [(420,1080,.51),(1450,4230,.34),(3180,6800,.17)], -.30, .21, .047)

    # II. The camera skims along the rim. Light shifts from the edge to the face.
    air('sweep', 1.56, 2.98, 4.70, [(120,310,.67),(350,780,.44),(1120,2990,.32)], -.31, .38, .048)
    bloom('sweep', 1.72, 3.26, 146.58, .84, 1.63, -.10, .147, felt)
    bloom('sweep', 2.41, 2.59, 293.38, .52, .62, .21, .067, metal, .008)
    air('sweep', 2.96, 3.52, 4.53, [(630,1630,.58),(1360,3300,.45),(4350,7220,.27)], -.18, .42, .036)
    bloom('sweep', 3.50, 1.54, 974.8, .043, .27, .28, .031, metal, .007)
    air('sweep', 3.82, 5.66, 7.58, [(96,252,.82),(233,840,.44),(778,1770,.22)], -.42, .16, .066)
    air('sweep', 4.48, 6.64, 8.92, [(886,1480,.43),(1350,2710,.28),(3980,6800,.18)], -.30, .46, .051)
    bloom('sweep', 3.80, 4.91, 97.83, 1.54, 2.52, -.02, .173, felt, .018)
    bloom('sweep', 4.38, 4.94, 219.79, 1.91, 1.70, .07, .117, felt)
    bloom('sweep', 5.62, 3.90, 329.72, 1.31, 1.55, .15, .084, metal, -.019)
    for i,(frame, pan, bright, gain) in enumerate(GLINTS):
        at = time_at(frame)
        strength = (.86,.67,1.,.78)[i]*gain
        air('glints', at-(.36,.24,.33,.27)[i], at, at+(.47,.40,.38,.64)[i],
            [(658,1350,.31),(2180,4750,.22),(4370,8720,.16)], pan-.095, pan+.095, .049*strength)
        bloom('glints', at-.090, 1.11, 1171.2*(1,.996,.999,1.004)[i], .105, .225, pan, .049*strength, metal, -.017)
        bloom('glints', at-.028, .67, 1952*bright, .029, .139, pan*.7, .032*strength, metal, .013)

    # III. Screen test and settle. Abstract editorial cues, not device recordings.
    a = time_at(TEST)
    air('light', a-.77, a+.023, a+.71, [(560,1220,.38),(1490,3950,.34),(4460,9050,.16)], -.31, .18, .023)
    bloom('light', a, 1.87, 975.6, .019, .256, .05, .076, metal, .006)
    bloom('light', a+.008, 1.82, 1461.8, .022, .176, -.15, .050, metal, -.004)
    bloom('light', a, 2.23, 194.8, .127, .72, .01, .133, felt, .016)
    bloom('light', a+.022, 1.93, 488.4, .087, .43, .18, .063, metal, -.007)
    z = time_at(ZERO)
    air('settle', z-.66, z+.045, z+1.60, [(140,480,.52),(435,1160,.43),(1950,4860,.18)], .29, -.18, .053)
    bloom('settle', z, 1.91, 97.6, .049, .473, .00, .224, felt, .039)
    bloom('settle', z+.008, 1.78, 292.5, .041, .347, .04, .105, metal, .006)
    bloom('settle', z+.089, 1.86, 390.32, .295, .576, -.22, .078, metal, .008)
    bloom('settle', z+.13, 1.82, 584.8, .368, .449, .26, .048, metal, .002)
    # Soft, unevenly decaying upper partials in the room.
    for freq, pan, delay in [(293.18,.32,0.),(292.48,-.34,.14),(390.58,.43,.095),(488.26,-.47,.20)]:
        for cue, length, gain in [(.08, 4.0,.030),(3.15,6.4,.042),(9.15,3.9,.026)]:
            bloom('sweep',cue+delay,length, freq, length*.37,length*.46,pan,gain,[(1.,1.,1.),(2.001,.105,.67)])

    # A short, asymmetrical room. The direct path stays dominant and mono-compatible.
    direct = mix.copy()
    for ms, amount in [(17,.078),(29,.059),(46,.042),(71,.031),(102,.022),(151,.014),(226,.008)]:
        lag = round(SR*ms*.001)
        mix[lag:, 0] += amount*direct[:-lag, 1]
        lag += 149
        mix[lag:, 1] += amount*direct[:-lag, 0]
    mix = sosfilt(butter(2, 42, fs=SR, btype='highpass', output='sos'), mix, axis=0)
    sec = np.arange(N)/SR
    mix *= (ease(sec/.040)*ease((DURATION-.018-sec)/.12))[:,None]
    return mix * 10**(MASTER_DB/20)


def write_pcm24(path, data):
    if not np.isfinite(data).all() or np.max(np.abs(data)) >= .99999:
        raise ValueError('Unsafe peak. Lower MASTER_DB before export.')
    raw = np.rint(data*(2**23-1)).astype('<i4',order='C').view('u1').reshape(-1,4)[:,:3]
    with wave.open(str(path), 'wb') as f:
        f.setparams((2, 3, SR, N, 'NONE', 'not compressed'))
        f.writeframes(raw.tobytes())


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Synthesize the 14-second Contour stereo SFX track')
    ap.add_argument('output', nargs='?', type=Path, default=Path('Contour-SFX.wav'))
    dest = ap.parse_args().output
    sound = synth()
    write_pcm24(dest, sound)
    print('WAV PCM24, stereo, 48000 Hz, 672000 sample frames, 14.000 s')
    print(f'Peak {20*np.log10(np.max(np.abs(sound))):.2f} dBFS')
