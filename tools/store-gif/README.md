# The moving store pictures

`apps/*/screenshots/emery_0_demo.gif` are recordings of the real apps in the emulator, with real
button presses. Only the countdown is faster, so a whole workout fits in half a minute.

1. Copy the repo to another folder, and there apply `demo.patch` (`patch -p0 < tools/store-gif/demo.patch`).
   It speeds up the countdown, fixes the clock at 10:30 and the first exercises of a random
   workout, gives each exercise other settings (color, ring or bar, clock bar, progress bar, seconds; the
   owner wants the GIFs to show the variety), and runs everything at half speed, because the emulator's screen can't be read faster.
2. Build and install that copy. Never release it.
3. `python3 record.py work.pkl emery wait:1.3:1 select:1:1 ...` presses buttons and records. Each
   step is button:seconds:speed. The seconds are those of the GIF; the speed is 1 for the lists,
   and 2.4 for a workout (it is recorded 2.4 times slower than it is shown).
4. `python3 make-gif.py work.pkl work.gif` leaves out half-drawn pictures and writes the GIF, in
   the colors a Pebble screen shows. A third number cuts it off after so many seconds.

The steps used:

- 7 Min Workout: `wait:1.4:2.4 select:37:2.4`, cut at 37.6 seconds
- Work It, with a custom workout "My morning" (Cat-cow 30, Warrior II 30, Glute bridges 45):
  `wait:1.3:1 select:1:1 wait:.1:1 select:.4:1 wait:1.1:2.4 select:14.3:2.4 select:1:2.4 back:.9:1
  back:.9:1 down:.33:1 down:.33:1 down:.33:1 down:.33:1 down:.33:1 down:.5:1 down:.5:1 down:1.1:1
  select:.4:1 wait:.8:2.4 select:9.2:2.4` (20 min was selected last)
