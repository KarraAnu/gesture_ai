# gesture_ai

Real-time hand gesture recognition from a webcam, built on MediaPipe hand
landmarks. Each hand is encoded as a binary string — one bit per finger,
curled or extended — so gestures become lookup keys rather than a trained
classifier.

## How the encoding works

MediaPipe returns 21 landmarks per hand. For the four fingers, a bit is set
by comparing the tip's `y` against the lower joint's `y` (tip below joint =
curled = `1`). The thumb is handled separately on the `x` axis, since it
folds sideways rather than down. Bits are ordered outward from the thumb for
both hands, so the same gesture yields the same string on either hand.

## Setup

Requires Python 3.11.

```bash
pip install -r requirements.txt
```

Then download the hand landmark model into the project root. It is not
committed — it is a 7.8 MB Google-distributed asset, not project code:

```bash
curl -O https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
```

## Running

Run from the project root, not from inside `demo_handtrack/`:

```bash
python demo_handtrack/visualize_keys.py
```

The script resolves `hand_landmarker.task` relative to the working
directory, so the project root is the only correct place to launch it from.
Press `q` to quit.

A window shows the webcam feed with the hand skeleton overlaid and the
current binary encoding for each detected hand.

## Layout

```
demo_handtrack/
  visualize_keys.py              # capture loop, overlay, entry point
  mediapipe_util/get_landmarks.py  # skeleton connections, landmark drawing
  image_read/landmark_interpret.py # landmarks -> binary finger encoding
hand_landmarker.task             # model (downloaded, gitignored)
```
