# Work It

[![Get it on the Pebble App Store](https://img.shields.io/badge/Get_it_on-Pebble_App_Store-55FF55)](https://apps.repebble.com/99e4930c529c4b6194df3d2f)

Workouts on your Pebble: random ones, the 7-Minute Workout, 7-Minute Advanced, and your own.

<img src="screenshots/emery_0_demo.gif" alt="Choosing a random workout, and three exercises, with the time sped up" width="200">

## How it works

- Pick a workout with UP and DOWN, and open it with SELECT. The next screen shows how long the
  exercises and the rests are. "Start" is selected already; the rows under it change the durations.
- The workout waits at the first exercise, with the figure moving. SELECT starts it.
- Black on white is work, white on black is rest. During a rest, the screen shows what comes
  next. The frame starts full and empties counterclockwise from the top.
- The top has the clock, and the time left in the whole workout. On round watches, the time
  left is at the bottom.
- The watch counts the end of an exercise down: a short buzz 2 seconds before, another 1 second
  before, and a long one at the end. It buzzes twice when the next exercise starts.
- DOWN goes ahead and UP goes back, one part at a time: from an exercise to the rest before
  the next one, then to that exercise, and so on. DOWN on the left side of an exercise
  skips the right side too. In a random workout, skipping doesn't make it shorter: another exercise
  comes at the end instead. After two thirds of an exercise (20 of 30 seconds), it counts as done.
- SELECT pauses and resumes. BACK pauses too, and a second BACK leaves the workout. During a
  pause, icons beside the buttons show what they do.
- At each change, the backlight comes on for a moment, as with a flick of the wrist. The
  watch's own backlight settings decide: with its ambient light sensor on, only in the dark.

## Workouts

- **Random workout:** pick full body, upper body, lower body, core, cardio or stretching, and then 5 to
  60 minutes. The exercises are different each time, and none comes back before all of its type have
  been used. Exercises with a left and a right side take two turns. The workout ends with the
  exercise that makes the minutes full. Under "Equipment", dumbbells, a kettlebell, a short and a long exercise band can be
  switched on: their exercises (32, 23, 7 and 14) are then mixed in with the upper body, lower body and core ones.
  Switch "Bodyweight" off there to get only exercises with your equipment.
- **7-Minute Workout:** 12 exercises of 30 seconds. The side plank is 15 seconds on each side,
  with a rest between them to turn over.
- **7-Minute Advanced:** 9 steps of 30 or 60 seconds with two dumbbells, after the New York
  Times' advanced 7-minute workout.
- **Your own:** up to 10, written on the phone.

## Durations

They can be changed on the watch, before a workout, or on the phone. Both show the same ones.

Your own workouts have their own exercise durations. If you change those on the watch, it is for
that one time; the workout stays as you wrote it. If the exercises aren't all equally long, all of
them get longer or shorter together, from x0.5 to x2.

**Long rests:** after every 5 exercises, the rest is 30 seconds long, so you can catch your breath. How
long and how often can be changed, or turned off with "None". The left and right side of an exercise
count as one, without a long rest between them. Random workouts have fewer exercises then, so they
still take the minutes you picked. The 7-minute workouts have no long rests.

## Settings (on the phone)

- **Exercise duration:** 30 seconds, or 15 to 60. The left and right side of an exercise take half of it each, except in stretches. "7-Minute Advanced" has some that take twice as long.
  In your own workouts, it counts for the exercises without a number.
- **Rest between exercises:** 5 seconds, or none to 60.
- **Long rest:** 30 seconds, or none to 120. It takes the place of a normal rest, so it must be longer.
- **Long rest every:** 5 exercises, or 2 to 10.
- **Equipment:** dumbbells, a kettlebell, a short band (a loop around the legs) and a long band (to stand on), off by default; and bodyweight, on by default. It can be changed on the watch too.
- **Countdown style:** a ring around the screen, or a bar at the bottom. The bar gets shorter
  during an exercise, and grows during a rest.
- **Countdown color:** 16 colours, for exercises. Black-and-white watches always show black.
- **Show workout progress bar:** a thin bar under the clock, or at the top without it, that fills
  up until the workout is done, in a lighter shade than the countdown. Off by default. On round
  watches with the ring, it is a second, thin ring.
- **Show time left in:** the workout, in minutes, or the exercise or rest, in seconds.
- **Show clock bar:** always, only when paused, or never. Without it, the figure is larger.
- **Animate exercise while paused:** off by default.
- **Add custom workout:** a name, and the exercises, one per line. A number at the end of a
  line is the seconds ("Plank 45"); without one it is the exercise duration. "Add an exercise" lists
  all exercises in the app. Anything else works too, with its name only. Up to 30
  exercises in a workout.

## Watches

Pebble Time, Pebble Time Round, Pebble 2, Pebble Time 2, Pebble 2 Duo and Pebble Round 2.

## Credits

- Inspired by 7-Minute+ by Ycleptic Studios. The figures here are new drawings.
- The 7-Minute Workout is the "7-minute workout" by Brett Klika and Chris Jordan (ACSM's Health
  & Fitness Journal, 2013). 7-Minute Advanced follows the New York Times' advanced version.
- The star on "Done" and the action bar icons are Pebble's own (the star is from the
  `pdc-sequence` example, MIT).
- The settings page uses [Clay](https://github.com/pebble-dev/clay).
