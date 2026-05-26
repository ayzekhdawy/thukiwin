import numpy as np
import wave
import struct

SAMPLE_RATE = 44100
DURATION = 600  # 10 dakika
CARRIER = 200.0  # Hz - taşıyıcı frekans
BEAT = 8.0       # Hz - binaural beat (8Hz alpha/theta sınırı)
AMPLITUDE = 0.5

t = np.linspace(0, DURATION, int(SAMPLE_RATE * DURATION), endpoint=False)

left  = (AMPLITUDE * np.sin(2 * np.pi * CARRIER * t)).astype(np.float32)
right = (AMPLITUDE * np.sin(2 * np.pi * (CARRIER + BEAT) * t)).astype(np.float32)

# Fade in/out (5 saniyelik)
fade_samples = int(5 * SAMPLE_RATE)
fade_in  = np.linspace(0, 1, fade_samples)
fade_out = np.linspace(1, 0, fade_samples)

left[:fade_samples]  *= fade_in
left[-fade_samples:] *= fade_out
right[:fade_samples]  *= fade_in
right[-fade_samples:] *= fade_out

# Stereo interleave
stereo = np.empty(len(left) * 2, dtype=np.float32)
stereo[0::2] = left
stereo[1::2] = right

pcm = (stereo * 32767).astype(np.int16)

output_path = "/home/user/thukiwin/8hz_alpha_binaural.wav"
with wave.open(output_path, 'w') as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SAMPLE_RATE)
    wf.writeframes(pcm.tobytes())

size_mb = len(pcm.tobytes()) / (1024 * 1024)
print(f"Olusturuldu: {output_path}")
print(f"Boyut: {size_mb:.1f} MB")
print(f"Sure: {DURATION // 60} dakika")
print(f"Sol kulak: {CARRIER} Hz")
print(f"Sag kulak: {CARRIER + BEAT} Hz")
print(f"Binaural beat: {BEAT} Hz (Alpha)")
