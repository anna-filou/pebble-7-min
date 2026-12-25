# The moving store pictures

`apps/*/screenshots/emery_0_demo.gif` are recordings of the real apps in the emulator, with real
button presses. Only the countdown is faster. The owner chose what they show, in bright colors:

- 7 Min Workout: jumping jacks with a red ring, push-ups with a blue bar, squats with a purple
  ring.
- Work It: choosing the type and the minutes, and the screen with the durations (quick), skaters with a blue ring, push-ups with a
  red ring, jump squats with a purple bar.
- The clock bar and the progress bar of the whole workout are there only with the bar, not with
  a ring.
- Red and purple are a bit more pastel than Pebble's own (`SOFTER` in `make-gif.py`).
- Each exercise takes 2 seconds, and "NEXT" 0.9.
- The figure moves on from "NEXT" into the exercise, as in the apps.

How to make them again:

1. Copy the repo to another folder, and there apply `demo.patch` (`patch -p0 < tools/store-gif/demo.patch`).
   It has the exercises above with their settings (`s_looks`), speeds up the countdown, fixes the
   clock at 10:30, and runs everything at half speed, because the emulator's screen can't be read
   faster.
2. Build and install that copy. Never release it.
3. `python3 record.py work.pkl emery wait:.7:1 select:.8:1 ...` presses buttons and records. Each
   step is button:seconds:speed. The seconds are those of the GIF; the speed is 1 for the lists,
   and 2 for a workout (it is recorded at half speed).
4. `python3 make-gif.py work.pkl work.gif .2` leaves out half-drawn pictures and writes the GIF.
   The number is where it starts, in seconds.

The steps used:

- 7 Min Workout: `select:9.5:2`, from .12 seconds
- Work It: `wait:.7:1 select:.8:1 select:.9:1 select:.4:1 wait:.4:2 select:10.5:2`, from .2
  seconds (30 min was selected last)
