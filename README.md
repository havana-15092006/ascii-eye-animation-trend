# ❤️ Romantic ASCII Eye Animation

A creative Python-based visual animation project that transforms a realistic eye video into colourful ASCII art. It combines video processing, character-based rendering, and particle reconstruction to create a cinematic visual experience.

## ✨ Features

- **Colour ASCII Art:** Converts video frames into detailed ASCII characters while preserving original colours.
- **Particle Reconstruction:** Starts with scattered characters that fly in from different directions and assemble into a complete portrait.
- **Slow-Motion Playback:** Plays the video at 0.5× speed for a dreamy visual effect.
- **Enhanced Colours:** Includes brightness, contrast, and saturation adjustments for a vibrant appearance.
- **Real-Time Animation:** Displays continuously changing video frames using Pygame.
- **Video Looping:** Automatically restarts the video when playback reaches the end.

## 🛠️ Technologies Used

- Python
- Pygame – Animation and rendering
- OpenCV – Video processing
- NumPy – Image and pixel manipulation

## 📁 Project Structure

```text
romantic-ascii-eye-animation/
│
├── ascii_eyes.py
├── girl_video.mp4
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/romantic-ascii-eye-animation.git
```

### 2. Navigate to the project directory

```bash
cd romantic-ascii-eye-animation
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install pygame opencv-python numpy
```

## 🎬 How to Run

1. Place your source video inside the project folder.
2. Rename it to `girl_video.mp4`.
3. Run the Python program:

```bash
python ascii_eyes.py
```

4. Watch the characters assemble into the portrait and transform into an animated ASCII video.

## 🎨 Customisation

The following parameters can be modified in `ascii_eyes.py`:

| Parameter | Description | Default |
|---|---|---|
| `COLS` | ASCII character density | 150 |
| `FONT_SIZE` | Character size | 10 |
| `PLAYBACK_SPEED` | Video playback speed | 0.5 |
| `BRIGHTNESS` | Brightness adjustment | 30 |
| `CONTRAST` | Contrast adjustment | 1.35 |
| `SATURATION` | Colour saturation | 1.4 |
| `ANIMATION_DURATION` |
