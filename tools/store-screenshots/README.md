# The store screenshots

`apps/*/screenshots/<platform>_<n>_<what>.png`: the first five of each platform go to the store, in
order (Work It has four on most). On Pebble Time 2, the first is the GIF (`emery_0_demo.gif`, see `tools/store-gif`), so its
`work` picture has another exercise.

They are the real apps in the emulator, but the time stands still, so that every watch shows the same
exercises in poses that are easy to recognize. The clock bar and the progress bar are there only with
the countdown bar, not with the ring, as in the GIFs.

How to make them again:

1. Copy the repo to another folder, and there apply `shots.patch` (`patch -p0 < tools/store-screenshots/shots.patch`).
   `shared/c/shots.h` lists the screens. DOWN goes from one to the next.
2. Build and install that copy. Never release it.
3. `python3 shoot.py emery OUT emery_1_work.png down emery_2_rest.png ...` presses buttons and takes
   the pictures. On Pebble 2 (diorite), a press from it counts as several: use `pebble emu-button` there.

- 7 Min Workout: each of its five pictures is one DOWN further.
- Work It: the list, `select`, 30 min, `select` for the durations, `select` for the workout, then DOWN.
  Colors: blue and a soft red, no green, and no long rest, which is confusing here. The
  exercises are the owner's choice too.
  `own_workouts` needs three custom workouts, written on the settings page.
