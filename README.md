# 🎵 Visualize Beats

### *See the rhythm. Trust the tempo.*

**Turn any song into a visual beat map — detect the BPM, plot every beat against the waveform, and know exactly where the rhythm lives.**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/librosa-Audio%20Analysis-FF6F00?style=for-the-badge" alt="librosa">
  <img src="https://img.shields.io/badge/matplotlib-Visualization-11557C?style=for-the-badge" alt="matplotlib">
  <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" alt="MIT License">
</p>

---

## 🥁 What Is This?

Ever wondered *exactly* how fast a song is — or whether that "128 BPM" club track is really 128, or secretly 64 with double-time hi-hats fooling your ear? **Visualize Beats** answers that question with math, not guesswork.

This tool loads an audio file, runs it through `librosa`'s beat-tracking algorithm, and lays the detected beats directly on top of the waveform — so you can literally **see** whether the rhythm detection nailed it.

> 🎧 No more trusting a black-box BPM number. See the receipts.

---

## ✨ Features

| 🚀 Feature | 💬 Description |
|---|---|
| 🎯 **Automatic Tempo Detection** | Estimates BPM using onset-strength analysis and beat-tracking |
| 📍 **Beat Timestamping** | Converts detected beats into precise second-by-second timestamps |
| ✅ **Cross-Validation** | Double-checks tempo using median beat-interval math to catch errors |
| 📊 **Waveform Overlay** | Plots red beat markers directly on the audio waveform |
| 🔍 **Zoomed Inspection** | Auto-generates a close-up view of the first 10 seconds for easy visual QA |
| 🐍 **Pure Python** | No paid APIs, no cloud services — runs entirely offline |

---

## 🖼️ Example Output

Running the script on a track produces two saved plots:

```
BPM: [129.19921875]
Cross-checked BPM (from beat intervals): 129.24...
Saved plot to beats_overlay.png
Saved zoomed plot to beats_overlay_zoom.png
```

The waveform is drawn in blue, and every detected beat gets a **red dashed line**. If the lines land squarely on the percussive hits, the algorithm nailed it. If they drift or skip alternating hits — congrats, you just caught a classic *octave error* (half/double tempo confusion) in the wild.

---

## ⚡ Quick Start

### 1️⃣ Install dependencies

```bash
pip install librosa matplotlib numpy --break-system-packages
```

### 2️⃣ Drop your audio file in the project folder

Rename it `sound.mp3`, or edit the filename inside `visualize_beats.py`.

### 3️⃣ Run it

```bash
python visualize_beats.py
```

### 4️⃣ Check your output

```
📁 beats_overlay.png        → full-track waveform with all beats marked
📁 beats_overlay_zoom.png   → zoomed-in first 10 seconds for detail
```

That's it. No config files, no setup wizards — just rhythm, visualized.

---

## 🧠 How It Actually Works

Under the hood, this isn't magic — it's signal processing:

1. **`librosa.load()`** decodes the audio into a waveform array and captures the sample rate.
2. **Onset detection** scans the signal for sudden bursts of energy (spectral flux) — the acoustic fingerprints of a beat.
3. **Beat tracking** finds the periodic pattern in those onsets using autocorrelation + dynamic programming to lock in a consistent tempo.
4. **`frames_to_time()`** converts abstract analysis frames into real, human-readable timestamps.
5. **Cross-checking** recomputes BPM from the median gap between beats — a fast sanity check against tempo-detection errors.

> 💡 **Pro tip:** Beat trackers can't always tell 65 BPM from 130 BPM apart — a slow beat with a strong off-beat pulse can look like a fast beat with every-other-beat detection. The visual overlay is your best defense against trusting a wrong number.

---

## 🎯 Use Cases

- 🎚️ **DJs & Producers** — verify BPM before beatmatching or syncing tracks
- 🕺 **Choreographers** — align movement cues to precise beat timestamps
- 🔬 **Audio ML Researchers** — sanity-check beat-tracking output before feeding it downstream
- 🎓 **Students & Hobbyists** — a hands-on intro to music information retrieval (MIR)

---

## 📦 Requirements

- Python 3.8+
- [`librosa`](https://librosa.org/) — audio analysis
- [`matplotlib`](https://matplotlib.org/) — plotting
- [`numpy`](https://numpy.org/) — numerical operations

---

## 🛠️ Roadmap

- [ ] Add support for batch-processing multiple audio files
- [ ] Export beat timestamps to CSV / MIDI click track
- [ ] Add `librosa.beat.plp()` mode for continuous tempo curves
- [ ] Interactive web version (upload → visualize → download)

---

## 🤝 Contributing

Found a groove this doesn't catch? PRs and issues are welcome — bring your weirdest, most syncopated test tracks.

---

## 📄 License

Released under the **MIT License** — free to use, modify, and remix (pun intended).

---

<p align="center">
  <em>Made for anyone who's ever tapped their foot and asked, "wait, what BPM is this actually?" 🎶</em>
</p>
