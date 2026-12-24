# 7 Min Workout

A 7-minute workout on your Pebble: a circuit of exercises, each with a moving figure and its
name in large type. A coloured frame shows the time that is left.

<table>
  <tr>
    <td align="center"><img src="screenshots/emery_1_list.png" alt="The list of workouts" width="200"><br>Workouts</td>
    <td align="center"><img src="screenshots/emery_2_ready.png" alt="Get ready for jumping jacks" width="200"><br>Rest</td>
    <td align="center"><img src="screenshots/emery_3_work.png" alt="Squats" width="200"><br>Work</td>
    <td align="center"><img src="screenshots/emery_4_pause.png" alt="Paused, with the action bar" width="200"><br>Paused</td>
    <td align="center"><img src="screenshots/emery_5_done.png" alt="Done" width="200"><br>Done</td>
  </tr>
</table>

## How it works

- Pick a workout with UP and DOWN, and start it with SELECT.
- Orange is work, blue is rest. During a rest, the screen shows what comes next ("Get ready
  for"). The frame starts full and empties counterclockwise from the top. On black and white
  watches, work is black and rest is grey.
- The watch buzzes twice when work starts, and once, longer, when a rest starts and at the end.
- DOWN goes ahead and UP goes back, one part at a time: from an exercise to the rest before
  the next one, then to that exercise, and so on.
- SELECT pauses and resumes. BACK pauses too, and a second BACK leaves the workout.
- At each change, the backlight comes on for a moment, as with a flick of the wrist. The
  watch's own backlight settings decide: with its ambient light sensor on, only in the dark.

## Workouts

- **Classic:** 12 exercises of 30 seconds.
- **Advanced:** 9 steps of 30 or 60 seconds with two dumbbells, after the New York Times'
  advanced 7-minute workout.
- **Your own:** up to 10, written on the phone.

## Settings (on the phone)

- The rest between exercises, and the time to get ready before the start (10 seconds each).
- **Add custom workout:** a name, and the exercises, one per line. A number at the end of a
  line is the seconds ("Plank 45"); without one it is 30. "Add an exercise" lists the
  exercises that have a figure. Anything else works too, with its name only. Up to 30
  exercises in a workout.

## Watches

Pebble Time, Pebble Time Round, Pebble 2, Pebble Time 2, Pebble 2 Duo and Pebble Round 2.

## Files

| File | What it is |
| --- | --- |
| `src/c/main.c` | The list of workouts and its clock, and messages from the phone |
| `src/c/workouts.c` | The workouts: the built-in ones, and yours, kept on the watch |
| `src/c/workout_screen.c` | A running workout: layout, frame, time, buttons |
| `src/c/figure.c` | Loads a figure, fits it to the space on the screen, draws it |
| `src/c/done_screen.c` | "Done" |
| `src/c/exercise_list.h` | The exercises (made by `tools/export-figures.py`) |
| `src/pkjs/index.js` | The phone side: opens the settings page and sends the settings |
| `src/pkjs/config.js` | The settings page, described for Clay |
| `src/pkjs/page-script.js` | Runs in the settings page: adding and deleting workouts, colours |
| `src/pkjs/textarea.js` | The box with several lines (the same as in 3 Tasks) |
| `src/pkjs/custom.js` | Reads your workouts and packs them for the watch |
| `src/pkjs/exercise-list.js` | The exercises, for the phone (made by `tools/export-figures.py`) |
| `resources/figures/` | The moving figures, as Pebble vector animations (made by `tools/export-figures.py`) |
| `resources/images/` | Launcher icon, Pebble's action bar icons, Pebble's star for "Done" |
| `tools/export-figures.py` | Turns the drawn exercises into the figures and the lists above |
| `tools/draw-menu-icon.py` | Draws the launcher icon from a figure |
| `tools/mockup/` | The figures themselves (`body.py`, `exercises.py`), and the scripts of the mockups |
| `test/custom-test.js` | Tests for `custom.js`: `node test/custom-test.js` |
| `design/mockups/` | The mockups from the design stage |
| `package.json`, `package-lock.json`, `wscript` | The project's settings and build script, as in every Pebble app |
| `.github/workflows/release.yml` | Builds a release on GitHub (the same in all PET Projects apps) |

## Credits

- Inspired by 7-Minute+ by Ycleptic Studios. The figures here are new drawings.
- The Classic workout is the "7-minute workout" by Brett Klika and Chris Jordan (ACSM's Health
  & Fitness Journal, 2013). Advanced follows the New York Times' advanced version.
- The star on "Done" and the action bar icons are Pebble's own (the star is from the
  `pdc-sequence` example, MIT).
- The settings page uses [Clay](https://github.com/pebble-dev/clay).
