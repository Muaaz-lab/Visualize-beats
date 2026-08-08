"""
Visualize detected beats overlaid on the audio waveform.
Requires: librosa, matplotlib, numpy
Install with: pip install librosa matplotlib numpy --break-system-packages
"""

import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np

# ---- 1. Load audio ----
audio, sr = librosa.load("sound.mp3")

# ---- 2. Detect tempo and beat frames ----
tempo, beat_frames = librosa.beat.beat_track(y=audio, sr=sr)
beat_times = librosa.frames_to_time(beat_frames, sr=sr)

print("Estimated BPM:", tempo)
print("Number of beats detected:", len(beat_times))

# ---- 3. Cross-check BPM from beat spacing ----
if len(beat_times) > 1:
    intervals = np.diff(beat_times)
    manual_bpm = 60 / np.median(intervals)
    print("Cross-checked BPM (from beat intervals):", manual_bpm)

# ---- 4. Plot waveform with beat markers ----
plt.figure(figsize=(14, 5))

# Draw the waveform
librosa.display.waveshow(audio, sr=sr, alpha=0.6, color="steelblue")

# Overlay a vertical red line at each detected beat
plt.vlines(beat_times, ymin=-1, ymax=1, color="red", linestyle="--",
           linewidth=1, label="Detected beats")

plt.title(f"Waveform with Detected Beats (Tempo ≈ {tempo[0]:.1f} BPM)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.legend()
plt.tight_layout()

# Save instead of plt.show() so it works in any environment
plt.savefig("beats_overlay.png", dpi=150)
print("Saved plot to beats_overlay.png")

# ---- 5. (Optional) Zoom into the first 10 seconds for clarity ----
plt.figure(figsize=(14, 4))
librosa.display.waveshow(audio, sr=sr, alpha=0.6, color="steelblue")
plt.vlines(beat_times, ymin=-1, ymax=1, color="red", linestyle="--", linewidth=1.2)
plt.xlim(0, 10)
plt.title("Zoomed View: First 10 Seconds")
plt.xlabel("Time (s)")
plt.tight_layout()
plt.savefig("beats_overlay_zoom.png", dpi=150)
print("Saved zoomed plot to beats_overlay_zoom.png")
