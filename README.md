# Workout apps for Pebble

Two apps that share most of their code:

- **[7 Min Workout](apps/7-min-workout/)**: the 7-minute workout and nothing else. It opens
  ready to start.
- **[Work It](apps/work-it/)**: random workouts, both 7-minute workouts, and your own. Not
  finished.

<table>
  <tr>
    <td align="center"><img src="apps/7-min-workout/screenshots/emery_1_work.png" alt="High knees, with an orange ring as the countdown" width="200"><br>7 Min Workout</td>
    <td align="center"><img src="apps/work-it/screenshots/emery_5_list.png" alt="The list of workouts" width="200"><br>Work It</td>
  </tr>
</table>

## Building

Each app is a normal Pebble project. In its folder (`apps/7-min-workout` or `apps/work-it`):

```bash
pebble build
```

## Files

What both apps use is in `shared/`, once. Each app has links to it (`src/c/shared`,
`src/pkjs/shared`, `resources/figures`, `resources/images/shared` and `wscript`), so a change
there is a change in both.

| File | What it is |
| --- | --- |
| **`apps/<app>/`** | **What is different in each app** |
| `src/c/main.c` | 7 Min Workout: opens the workout. Work It: the lists of workouts and minutes |
| `src/c/start_screen.c`, `src/c/list.c` | Only Work It: the screen before a workout, with the durations; and what all its lists have in common |
| `src/c/equipment_screen.c` | Only Work It: the switches for equipment |
| `src/c/app_config.h` | Whether the app has every workout and exercise |
| `src/pkjs/index.js` | The app's name for the settings page, and whether it has custom workouts |
| `package.json`, `package-lock.json` | Name, version, and the list of figures and images |
| `resources/images/menu_icon.png` | Launcher icon, drawn by `design/icons/draw-icons.py` |
| `design/icons/`, `screenshots/` | Icons and pictures for the store and the README |
| **`shared/c/`** | **The watch side** |
| `app.c` | Starting and stopping, messages from the phone, the clock's minutes |
| `workouts.c` | The workouts: the built-in ones, and yours, kept on the watch |
| `random_workout.c` | Chooses the exercises of a random workout |
| `workout_screen.c` | A running workout: layout, frame, time, buttons |
| `figure.c` | Loads and unpacks a figure, fits it to the space on the screen, draws it |
| `clock_strip.c` | The strip with the time, on the list and during a workout |
| `done_screen.c` | "Done" |
| `exercise_list.h` | The exercises (made by `tools/export-figures.py`) |
| **`shared/js/`** | **The phone side** |
| `phone.js` | Opens the settings page, and sends the settings |
| `config.js` | The settings page, described for Clay |
| `built-in.js` | The built-in workouts' seconds, for the workout length on the settings page |
| `page-script.js` | Runs in the settings page: colours, adding and deleting workouts |
| `textarea.js` | The box with several lines (the same as in 3 Tasks) |
| `custom.js` | Reads your workouts and packs them for the watch |
| `exercise-list.js` | The exercises, for the phone (made by `tools/export-figures.py`) |
| **`shared/`** | **The rest** |
| `figures/` | The moving figures, as packed Pebble vector animations (made by `tools/export-figures.py`) |
| `images/` | Pebble's action bar icons, the dots of the progress bar, Pebble's star for "Done" |
| `wscript` | The build script |
| **Outside the apps** | |
| `tools/exercise_list.py` | All exercises: name, type, whether they have two sides or need dumbbells or a kettlebell |
| `tools/export-figures.py` | Turns that list and the drawn exercises into the figures and lists, and adds them to each app's `package.json` |
| `tools/store-gif/` | How the moving store pictures are recorded |
| `tools/mockup/` | The figures themselves (`body.py`, `exercises.py`, `more_exercises.py`), and the scripts of the mockups |
| `test/custom-test.js` | Tests for `custom.js`: `node test/custom-test.js` |
| `test/random-test.c` | Tests for `random_workout.c`; the command is at its top |
| `test/built-in-test.js` | Checks that `built-in.js` matches the watch: `node test/built-in-test.js` |
| `design/mockups/` | The mockups from the design stage |
| `.github/workflows/release.yml` | Builds a release of one app on GitHub |

## Credits

- Inspired by 7-Minute+ by Ycleptic Studios. The figures here are new drawings.
- The 7-Minute Workout is the "7-minute workout" by Brett Klika and Chris Jordan (ACSM's Health
  & Fitness Journal, 2013). 7-Minute Advanced follows the New York Times' advanced version.
- The star on "Done" and the action bar icons are Pebble's own (the star is from the
  `pdc-sequence` example, MIT).
- The settings page uses [Clay](https://github.com/pebble-dev/clay).
