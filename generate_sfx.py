import wave
import math
import struct
import os

def write_wav(filename, samples, sample_rate=44100):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with wave.open(filename, 'wb') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(sample_rate)
        for s in samples:
            s = max(-1.0, min(1.0, s))
            val = int(s * 32767)
            f.writeframesraw(struct.pack('<h', val))

def gen_tick(sample_rate=44100):
    duration = 0.05
    num_samples = int(duration * sample_rate)
    samples = []
    freq = 1500.0
    for i in range(num_samples):
        t = i / sample_rate
        # Exponential decay envelope
        env = math.exp(-100.0 * t)
        val = math.sin(2 * math.pi * freq * t) * env
        samples.append(val)
    return samples

def gen_pop(sample_rate=44100):
    duration = 0.12
    num_samples = int(duration * sample_rate)
    samples = []
    # Upward frequency sweep
    f_start = 200.0
    f_end = 650.0
    for i in range(num_samples):
        t = i / sample_rate
        p = t / duration
        freq = f_start + (f_end - f_start) * p
        # Quick attack and decay
        env = 1.0 if p < 0.2 else math.exp(-15.0 * (t - 0.2 * duration))
        val = math.sin(2 * math.pi * freq * t) * env
        samples.append(val)
    return samples

def gen_chime(sample_rate=44100):
    duration = 1.5
    num_samples = int(duration * sample_rate)
    samples = [0.0] * num_samples
    
    # Beautiful pentatonic/major arpeggio: C5, E5, G5, C6
    notes = [523.25, 659.25, 783.99, 1046.50]
    delays = [0.0, 0.08, 0.16, 0.24]
    
    for note, delay in zip(notes, delays):
        start_idx = int(delay * sample_rate)
        for i in range(start_idx, num_samples):
            t = (i - start_idx) / sample_rate
            env = math.exp(-3.0 * t)
            # Add basic sine + a bit of chime harmonics
            val = (math.sin(2 * math.pi * note * t) + 
                   0.5 * math.sin(2 * math.pi * note * 2 * t) +
                   0.25 * math.sin(2 * math.pi * note * 3 * t)) / 1.75
            samples[i] += val * env * 0.45
            
    return samples

def gen_whoosh(sample_rate=44100):
    duration = 0.45
    num_samples = int(duration * sample_rate)
    samples = []
    
    # Whoosh is a frequency sweep from low to mid-high
    f_start = 80.0
    f_end = 450.0
    for i in range(num_samples):
        t = i / sample_rate
        p = t / duration
        # Frequency ramp
        freq = f_start + (f_end - f_start) * p
        # Smooth envelope (sinusoidal ramp up and down)
        env = math.sin(math.pi * p)
        val = math.sin(2 * math.pi * freq * t) * env * 0.7
        samples.append(val)
    return samples

def gen_shuffle(sample_rate=44100):
    duration = 0.7
    num_samples = int(duration * sample_rate)
    samples = []
    
    # Wobbling frequency effect to sound like cards shuffling or letters rolling
    for i in range(num_samples):
        t = i / sample_rate
        p = t / duration
        # Wobble frequency using a modulator
        mod = math.sin(2 * math.pi * 15 * t)
        freq = 150.0 + 120.0 * mod
        env = math.sin(math.pi * p)
        val = math.sin(2 * math.pi * freq * t) * env * 0.6
        samples.append(val)
    return samples

if __name__ == "__main__":
    write_wav("assets/tick.wav", gen_tick())
    write_wav("assets/pop.wav", gen_pop())
    write_wav("assets/chime.wav", gen_chime())
    write_wav("assets/whoosh.wav", gen_whoosh())
    write_wav("assets/shuffle.wav", gen_shuffle())
    print("SFX files generated successfully in assets/ directory.")
