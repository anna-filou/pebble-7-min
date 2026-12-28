# 7 Min Workout

[![Get it on the Pebble App Store](https://img.shields.io/badge/Get_it_on-Pebble_App_Store-55FF55)](https://apps.repebble.com/822190dfe1114394a1805f6e)

A 7-minute workout on your Pebble: 12 exercises, each with a moving figure and its name in
large type. A thick frame shows the time that is left. Open the app, press SELECT, and go.

<img src="screenshots/emery_0_demo.gif" alt="Three exercises, with the time sped up" width="200">

<table>
  <tr>
    <td align="center"><img src="screenshots/emery_1_work.png" alt="High knees" width="200"><br>Work</td>
    <td align="center"><img src="screenshots/emery_2_rest.png" alt="Next: triceps dips" width="200"><br>Rest</td>
    <td align="center"><img src="screenshots/emery_4_paused.png" alt="Step-ups, paused, with the action bar" width="200"><br>Pause</td>
    <td align="center"><img src="screenshots/emery_5_done.png" alt="Done" width="200"><br>Done</td>
  </tr>
</table>

## How it works

- There is no menu: the app opens at the first exercise, paused, with the figure moving. SELECT
  starts it.
- Black on white is work, white on black is rest. During a rest, the screen shows what comes
  next. The frame starts full and empties counterclockwise from the top.
- The top has the clock, and the time left in the whole workout. On round watches, the time
  left is at the bottom.
- The watch counts the end of an exercise down: a short buzz 2 seconds before, another 1 second
  before, and a long one at the end. It buzzes twice when the next exercise starts.
- DOWN goes ahead and UP goes back, one part at a time: from an exercise to the rest before
  the next one, then to that exercise, and so on.
- SELECT pauses and resumes. BACK pauses too, and a second BACK leaves the app. During a
  pause, icons beside the buttons show what they do.
- At each change, the backlight comes on for a moment, as with a flick of the wrist. The
  watch's own backlight settings decide: with its ambient light sensor on, only in the dark.

The exercises take 30 seconds each. The side plank is 15 seconds on each side, with a rest
between them to turn over.

## Settings (on the phone)

- **Exercise duration:** 30 seconds, or 15 to 60. Each side of the side plank takes half of it.
- **Rest between exercises:** 5 seconds, or none to 60.
- **Countdown style:** a ring around the screen, or a bar at the bottom. The bar gets shorter
  during an exercise, and grows during a rest.
- **Countdown color:** 16 colours, for exercises. Black-and-white watches always show black.
- **Show workout progress bar:** a thin bar under the clock, or at the top without it, that fills
  up until the workout is done, in a lighter shade than the countdown. Off by default. On round
  watches with the ring, it is a second, thin ring.
- **Show time left in:** the workout, in minutes, or the exercise or rest, in seconds.
- **Show clock bar:** always, only when paused, or never. Without it, the figure is larger.
- **Animate exercise while paused:** off by default.

## Watches

Pebble Time, Pebble Time Round, Pebble 2, Pebble Time 2, Pebble 2 Duo and Pebble Round 2.

## Credits

- Inspired by 7-Minute+ by Ycleptic Studios. The figures here are new drawings.
- The 7-Minute Workout is the "7-minute workout" by Brett Klika and Chris Jordan (ACSM's Health
  & Fitness Journal, 2013).
- The star on "Done" and the action bar icons are Pebble's own (the star is from the
  `pdc-sequence` example, MIT).
- The settings page uses [Clay](https://github.com/pebble-dev/clay).
