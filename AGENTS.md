## Project Overview

Two workout apps for Pebble watches in one repo: exercises with a moving figure, the exercise
name in large type, and a thick frame that empties as the time runs out.

- **7 Min Workout** (`apps/7-min-workout`): the 7-Minute Workout and nothing else. No menu: it
  opens paused at the first exercise. Meant to stay this simple (the owner's decision). Finished as far
  as the owner is concerned (in the store since 0.6.7, then 1.0.0): keep its look and behaviour
  exactly as they are unless asked. New work is for Work It only. The code is still shared as much as
  possible, so a change in `shared/` that 7 Min Workout can't show (such as smaller files) goes to both.
  An exercise has the same figure in both apps, always (the owner's rule): one file in `shared/figures`.
  A better figure goes to both, with a new version of each.
- **Work It** (`apps/work-it`): the all-in-one app, with a list: random workouts, as in the old
  Sworkit app (the name is a wordplay on it), both 7-minute workouts, and custom workouts written
  on the phone. Every exercise in the app has a figure; other names in custom workouts are shown alone.

What both use (the workout screen, the exercises with their names and figures, the settings
page) is in `shared/`, once. Never copy code between the apps: put it in `shared/`. See "Files"
in README.md. After a change in `shared/`, build and check both apps, and give the new version
number to the ones you send.

**Status:** 7 Min Workout is in the store; Work It goes there as 1.0.0 (texts: `apps/work-it/STORE-LISTING.md`),
and gets more exercises later. The apps work in the emulator on all platforms; the owner tests on
the watch. The mockups are in `design/mockups/`. Inspired by 7-Minute+ by Ycleptic Studios
(credit it in the README and the store listing). The figures are our own drawings; don't copy
its artwork.

## Read first

- `notes/preferences.md` - how the owner wants Pebble apps to look, how the
  code should be written, and how to work with them. Follow it.
- `notes/ideas.md` - ideas the owner has parked for later versions.

## Design rules for this app

- Contrast first, and no colour during a workout unless the owner of the watch picks one: work is black on white, rest is white on
  black. The owner uses a red backlight at night, which hides red and orange.
- Exercise names are the largest text that fits (Gothic 28 Bold on emery).
- No dark reds: on a real Pebble screen they are hard to see (the owner's
  rule from Carbon Ion). Colours come from the Pebble 64-colour palette.

## Workouts

- 7-Minute Workout ("Classic" in the code): 12 exercises, 30 s each, 5 s rest. The
  side plank is two steps of 15 s, left and right, so there is a rest to turn over
  (the owner's request). 7:00 in all. The arms take turns in the push-up and rotation. The 2013
  paper (Klika and Jordan, ACSM's Health & Fitness Journal) couldn't be read from here;
  summaries say 30 s for each exercise and nothing clear about the side plank's sides.
- 7-Minute Advanced (New York Times; confirmed by the owner from the article's chart),
  in order: reverse lunge, elbow to instep with rotation, alternating sides
  (30 s); lateral pillar bridge, left (30); push-up to row to burpee (60);
  lateral pillar bridge, right (30); single-leg Romanian deadlift to curl to
  press (60 for each leg, so two steps); plank with arm lift (30); lateral
  lunge to overhead triceps extension (60); bent-over row, alternating arms
  (60). 7 minutes of work, 7:40 with 5 s rests.

## Decided by the owner

- Names: 7 Min Workout and Work It.
- Look: the name above the figure, and the countdown as a thick square frame in black (work)
  or white (rest), without lines around it.
- "Countdown style" is a setting: the frame (called "Ring" there, the default) or a bar along the
  bottom, without a frame. The bar's moving end goes from left to right: during an exercise it
  empties from the left, and during a rest it fills from the left.
- "Countdown color" is a setting: black (the default) or 15 others that stand out on white, light
  ones, red and orange included: not everyone has the owner's red backlight. Rests stay white on
  black.
- While paused, the frame or bar keeps its colour. The action bar beside it is black, or white
  with black icons when the frame is black.
- Settings page: the names and the order are the owner's, in American English ("color"), with
  almost no subtitles, in three sections without headings: the durations, the countdown's
  style and color, and everything else.
- "Exercise duration" is a setting: 30 s by default. The built-in workouts scale with it (the side
  plank takes half, the 60 s ones of Advanced twice as long). Custom exercises without a number
  use it too. The settings page shows how long the built-in workouts take with the chosen
  durations; their steps are also in `shared/js/built-in.js` (`node test/built-in-test.js`).
- "Show workout progress bar" is a setting, off by default: a thin bar fills from the
  left with the part of the whole workout that is done; what is left is dotted. It is one shade
  lighter than the countdown (dark grey for black), because the exercise matters most and must
  stand out most. It is under the clock; without the clock it is at the top and thicker, because
  the watch's edge hides a thin one from some angles. The small gap between it and the frame
  stays (the owner saw mockup 34 without it). On round screens with the ring, it is a
  thin second ring.
- Buzzes: an exercise ends with a countdown of three, a second apart: mild, mild, and strong
  exactly at the end. A rest ends with a double buzz. The SDK can't set the strength, so mild is
  short (100 ms) and strong is long.
- "Show time left in" is a setting: the whole workout (the default) or the exercise or rest, whose
  seconds are in the corner as a number alone. With the strip, both are shown (on round
  screens, only the seconds).
- The strip has large type only on Pebble Time 2; every other watch gets smaller type
  (18 instead of 24 points), and rectangular ones a lower strip (22 instead of 28 pixels). See mockup 37.
- The strip during a workout: the time in bold on the left, the time left in the whole workout
  on the right in regular weight. On round screens, the time is at the top and the time left
  at the bottom. The strip is a setting ("Show clock bar": always, only when paused, never); without it, "8 min" is in the
  corner. In the list,
  the time and the date are centred (on round screens, the time alone).
- A workout opens paused at its first exercise, with the figure moving, so people see the
  exercise and what the buttons do. No countdown before the start. In later pauses the figure
  stands still to save the battery, unless a setting keeps it moving.
- Built-in workouts are called "7-Minute ..." and show no minutes in the list: with longer
  rests they take more than 7, which looks wrong.
- 7 Min Workout: the launcher icon and the store icon show the same drawing: a 7 in the app's frame (the
  other candidate was a jumping jack, `apps/7-min-workout/design/icons/candidates/`).
- Work It: the launcher and store icons are a jumping jack (on light blue in the store), traced from the
  app's own figure, with the arms halfway up. The 7's frame is 2 pixels thick, as in 3 Tasks' icon.
- The first store picture of each app is a short GIF of the app working (`screenshots/emery_0_demo.gif`):
  three exercises, each with another bright color and other settings, chosen by the owner.
  `tools/store-gif/README.md` says which, and how it is made. The other store pictures, four or five for each
  watch, are made with `tools/store-screenshots/` (see its README).
- 7 Min Workout has no menu, no advanced workout and no custom workouts; Work It has them.
- The figures are thick, like pictograms: a real torso, white lines where a limb
  crosses the body, no cap (the owner sent reference pictures). Bones keep their
  length, hands and feet on the floor stay put, and a movement only stops where a
  person would. `tools/mockup/body.py` draws and moves them,
  `exercises.py` and `more_exercises.py` have the key poses, `moves.py` the screens of mockups 24 and 25, and
  `tools/export-figures.py` turns them into the app's files. The owner approved the
  figures. `poses.py` has the old thin figures of mockups 1 to 23.
- Only calf raises, reverse plank, hamstring stretch, chest stretch, pigeon pose, hollow body, supermans and triceps extensions show feet (short ones); other
  figures have none. In the chest stretch and the triceps extensions they show which side is the front.
- From the owner's corrections: elbows bend the way a person's do; what is in front must not change
  abruptly (change the `order` of a traced figure only where nothing overlaps); in jumps the hips go up
  and down; in the skater the opposite arm and leg go together (hand to foot), the thigh hides most of the free foot, and
  the raised arm is behind the body; the side bend has one hand on the hip; the
  pigeon pose is seen from the side (from the front looked very wrong), with the calf flat on the floor;
  hollow body has straight arms along the body and toes up, so it doesn't look like the superman, which has its toes down; a far arm
  comes from behind the body, never from the near shoulder; a far arm starts
  behind the legs, and both arms are in front when they come to the near side.
- Wood chops follow the Sworkit video: the feet stay, the body tips over the front leg, then turns and reaches up. The body
  keeps the same width (as from the side), although the person turns: wider shoulders on the way looked like a changing
  perspective, and a front view like an odd squat. The leg nearest to us changes as the person turns (left, then right),
  while the hips are side by side; with the same leg in front all the time, the legs seemed to swap. Both arms show and meet at the dumbbell: from the
  side, the far one comes from behind the chest; both are in front of the body only while the person faces us. The goblet squat's one dumbbell is between the arms: the near arm is drawn
  over its bar, both plates stay clear. In the deadlift the hips go far back, and the dumbbell goes straight up and down, close to the legs.
- Squats (all kinds: `squat` in `exercises.py`): the hips go back first, the knees go forward only a little and last, and the
  shoulders stay above the feet. Check the knee's path, not only the end poses: between two poses with the hip in a straight line,
  the knees shot forward and came back.
- After a new figure, check the bends: seen from the side, elbows and knees bend in opposite directions. In the
  steam engine the elbow comes down close to the knee. The owner likes the bird dog as it is (head in line with the body).
- Draw a pose from pictures of a person doing it, not from imagination (the owner's rule, after two
  rounds of odd figures). Nearly all figures were compared with photos, and about 20 are traced from them: `Traced` in
  `body.py`, with points in the photo's pixels. Sources that a cloud session can reach: the exercise videos on
  sworkit.com (`https://storage.googleapis.com/sworkit-assets/video/ios/<name>.mp4`; the names are on
  sworkit.com/exercises) and the public-domain photos of github.com/yuhonas/free-exercise-db. Only the pose
  comes from a photo; don't add photos to the repo. Keep our own view where it is clearer
  than the photo's (the quad stretch stays from the side). If unsure about a redesign, ask the owner, with the
  photo and the figure next to each other. A pose that is hard to read shows how to get into it.
  From the front, arms go around the head and not behind it (tree pose). From the
  side, an arm passes in front of the head, never behind it so that the hand comes out on the other side.
- Side plank, plank and wall sit don't move. Dumbbells stay in the hands
  throughout, also in the burpee. The plank's arm lift goes forward.
- From the owner's corrections: seen from the front, legs are straight (jumping
  jacks) and a bent leg points at the viewer; the side lunge's long leg is
  completely straight, and its press goes straight up (elbows not out); the side
  plank is the front-facing figure tipped onto its side (from the side it looks like
  a push-up), the free arm along the body (C in mockup 27), the forearm on the floor
  towards the viewer;
  the twist has straight arms on the floor (no elbow to the instep, although the
  article's name has it); the crunch curls the upper back only; the head stays in line with
  the body in planks. The newest full set is mockups 24 and 25.
  In the arm lift, the near arm passes in front of the head. The torso narrows
  towards the hips, so it joins the legs without a bulge.
- How the Advanced exercises go (from search extracts of a playerstrust.com page
  that quotes the Times; the article itself can't be read from here): plank with
  arm lift alternates arms quickly; the side lunge is a wide step, stand up, press
  overhead, lower to the shoulders, other side; the twist brings the elbow to the
  front foot, then an arm up to the ceiling.
- No rounded corners: they don't fit the Pebble look (owner's rule).
- A round or framed countdown starts full and empties counterclockwise from
  12 o'clock, as in
  the owner's current app (`11-countdown.gif`). Mockups 1, 2, 5, 7 and 8 are
  older and show it the wrong way round.
- The rest screen shows the next exercise clearly: "NEXT" in bold capitals, its name and
  figure, in the same layout as the work screen. When the rest ends by itself, the figure moves on
  into the exercise; when a button skips the rest, it starts from the beginning.
  In Work It, if a long name leaves no room for the figure there (small screens), it gets one line,
  ending in "...".
- Rest: 5 s by default, a setting on the phone.
- Buttons: DOWN goes to the next part and UP to the one before, also while running
  (exercise, rest, exercise...). SELECT pauses.
- All figures look like the same little person: the same size where they fit, and the
  same gap under the head from the front as from the side.
- Backlight: comes on for a moment when an exercise or rest starts by itself, wanted only
  when it is dark. `light_enable_interaction` leaves that to the watch's own settings.
- Random workouts (Work It), mockup 33: pick a type, then the minutes (5, 10, 20, 30, 45 or 60; the
  last choice is selected again), and the workout waits paused at its first exercise. How the
  exercises are chosen is in `design/exercises.md`. Settings to leave out jumping or floor exercises are only ideas
  (`notes/ideas.md`): the owner worries that they make the app too complex.
- The screen before every workout (Work It, mockup 44): "Start" (selected), the exercise duration and
  the rest. The owner wants to see the durations right then, not in a row of the first list, which
  nobody notices any more after a while. For random and built-in workouts, a change is the same setting
  as on the phone. For custom ones it counts for that one time only: another duration, or x0.5 to x2 if
  the exercises differ. Call that "Exercise durations", not "times" ("x2" would sound like
  repeating the workout). The font has no "×".
- Long rests (Work It, A of mockup 45): 30 s after every 5 exercises by default, as in Sworkit. A row of
  its own under "Rest", not both in one row, although it is below the edge at first (the owner's choice).
  The screen says "LONG REST" instead of "NEXT". Not in the 7-minute workouts, never between the two
  sides of an exercise, and only if longer than the normal rest. They count in the length of random workouts.
- Skipping in random workouts (Work It) doesn't make them shorter (the owner's idea: someone who can't do an exercise still wants the 20
  minutes). Another exercise comes at the end, and UP takes it away again (`prv_move_end` in `workout_screen.c`; `random_workout_choose`
  makes spares). An exercise that is skipped partway doesn't count at all, but from two thirds on (20 of 30 seconds) it counts as done and
  isn't replaced, so that many skips don't make the workout much longer (the owner's rules). The length of the workout is rounded up. It doesn't count for the long rests either, or the time would jump.
  The 7-minute and custom workouts are fixed lists and do get shorter.
- DOWN during the left side skips the right side too, and UP then goes back to the left one (Work It, all workouts; the owner's choice).
  After two thirds of the left side, it counts as done, so DOWN goes to the right side then.
- Equipment (Work It, B of mockup 47, and 48): a row "Equipment" under "Start" of random workouts opens a list with
  switches, which are also on the phone. What is on is mixed in with the exercises without equipment. Dumbbells,
  one kettlebell, a short band and a long band. With more than two switches on, the row says "3 of 5" or "All", because the names don't fit. Types
  without such exercises (cardio, stretching) don't show the row. To add one: a bit in `random_workout.h`, a note in
  `tools/exercise_list.py` (and `export-figures.py`, `figures.py`), a line in `equipment_screen.c` and one in `config.js`.
  Of more upper body exercises without equipment, the owner wanted only diamond push-ups.
- "Bodyweight" is the first switch of the equipment, on by default. Off, random workouts have only exercises with what is on: full body leaves
  out cardio then, and one type alone with fewer than two such exercises (core with a long band) uses bodyweight ones anyway. With everything
  off, it goes on again. In the numbers for the watch it is a bit that means "off" (16), so older settings still work.
- Dumbbells or a kettlebell: an exercise that is much the same with either (goblet squats, halo, thrusters...) is used with both, whichever
  the figure shows (the owner's idea). In `exercise_list.py` it has both notes. Not the ones that need two dumbbells, nor kettlebell swings.
- "One-arm curl" is bicep curls for a kettlebell.
- In random workouts, the two sides of an exercise take half the time each, so together they count as one; those of a stretch take the full time each
  (the owner's choice).
- "Weighted ..." is the name of a bodyweight exercise with a dumbbell or a kettlebell, "Band ..." with the long band.
  Hammer curls show the dumbbells from their side, as the thumbs are up; that is what tells them from bicep curls. In the weighted crunches
  the shins are up, or they look like the weighted sit-ups. The push press is seen from the side:
  from the front, the knees only went outwards, not like a squat. On the back, the elbows are on the floor side, never above the arm (glute bridges).
  The owner had band side bends and band Russian twists removed: too hard to do.
- No exercises that are too easy to be one: the owner had step touch and overhead arm claps removed. Arm circles, good mornings and standing side
  crunches stay: they are a little rest in a long workout.
- Two kinds of exercise bands, both closed loops: the short one goes around the legs, the long one (what the owner has and means by "bands") is stood on, for
  exercises as with weights. Pull-aparts and pull-downs need the long one.
- The seven short band exercises follow Sworkit's videos (`resistance-loop-...`, `no-moneys`). `band` in `body.py` draws two strands, or it looks like a stick; in the hands, the hands are on top.
  Left out, because Work It has them without a band: donkey kicks, fire hydrants, hip raises and side leg lifts.
- The long band exercises follow Sworkit's `resistance-band-...` videos (a tube with handles there) and free-exercise-db's photos. None needs a door or
  a hook. From the front, the closed loop shows: a line from hand to hand, or two strands at each side. From the side, it is one line.
  The owner's corrections: hands wide apart in the shoulder press; in the bent-over row, the legs almost straight, the hips far back and the body
  tilted well forward, but less than with dumbbells (too upright looked hunched); in the front squats the band goes around the outside of the legs. Names start with "Band", as many are there with dumbbells too.
- The kettlebell exercises have one kettlebell each. They follow Sworkit's videos (`kettlebell-...`), except thrusters and sumo squats (from free-exercise-db's photos), which it doesn't have. `kettle` in `body.py` draws it: always with
  its handle seen from the front, so it is easy to recognize. In thrusters and sit-ups the ball is up. In the swings it goes back between the legs
  (`through` in `body.py`: the near leg is in front of it); in single leg deadlifts it hangs in front of the leg, never over it (the owner's corrections).
- Custom workouts (Work It): an "Add custom workout" button on the settings page, as
  many as the owner wants within reason (proposed limit: 10).

## Supported Platforms

basalt (Pebble Time), chalk (Pebble Time
Round), diorite (Pebble 2), emery (Pebble Time 2, 200x228), flint (Pebble 2
Duo) and gabbro (Pebble Round 2). See `targetPlatforms` in each package.json.
aplite (Pebble classic) is left out for now. The owner tests on emery only.

## Architecture

The files named here are in `shared/c` and `shared/js`.

1. **Figures**: `tools/export-figures.py` samples each exercise 16 times a
   second and makes a Pebble Draw Command sequence, which the watch's own code
   draws. They are not GIFs or bitmaps. The files (`shared/figures/`) are packed: the 18 of the
   7-Minute Workouts take 32 KB instead of 149 KB, and all 129 take 159 KB. `pack` in `export-figures.py` describes the format, and
   `prv_unpack` in `figure.c` turns a file back into the sequence in memory. The SDK has no
   function for a sequence in memory, but its layout is the same as in a .pdc file after the first
   8 bytes.
   Points are 13.3 fixed point, 4 times larger than drawn. Joints are lines with
   round ends (two equal points make a dot), because PDC circles only have
   whole-pixel centres and shake.
2. **Fitting** (`figure.c`): after loading, all frames are measured per row,
   and the points are scaled once to the largest size that fits a "room"
   function (clear of the frame or ring, the seconds and the action bar). The
   right side is the same file, mirrored.
3. **Stray dashes**: the firmware draws a dash of a few pixels beside thick lines that
   are almost upright or almost flat and whose end lies between two pixel rows or
   columns. So `prv_snap_straight_lines` moves such ends to whole pixels (steeper than 1:4; 1:5 left
   a tick at the raised hands in some sizes). To check a
   change, draw every frame in a test build and look for thin dark runs with white on
   both sides, along rows and columns (`graphics_capture_frame_buffer`).
4. **Time** (`workout_screen.c`): one linear `Animation` as long as the rest or
   the work; its end starts the next part. Pausing unschedules it.
5. **Pause**: a new `ActionBarLayer` each time. One that is removed while its
   button is down keeps that icon nudged when it is shown again. `prv_tint` gives the icons and
   the dots of the progress bar (`shared/images/dots.png`) their colour, by changing the image's
   palette. The dots are a tile, because drawing lines instead was too slow: the buttons stopped
   responding.
6. **Settings**: the phone keeps them (localStorage), and sends them in one
   message when saved and whenever the watch app opens. The custom workouts are
   one byte array; its layout is in `workouts.c`, and `custom.js` writes it.
   Limits (10 workouts, 30 exercises, 3000 bytes) are in both.
   Durations and equipment that are changed on the watch go to the phone, which stores them and sends everything
   again. Until the watch gets its own ones back (`s_unsent`), it ignores the phone's.
7. **Settings page**: `config.js` makes the page for each app; only Work It's has custom
   workouts. Clay can't add sections while the page is open, so the
   page always has 10 workout sections and `page-script.js` hides the unused ones.
8. **Exercises**: `tools/exercise_list.py` lists them all; `tools/export-figures.py` makes the
   lists for the watch and the phone from it. An exercise's place in the list is stored in custom
   workouts, so add new ones at the end only, and never move or remove one now that Work It is about to be in the store. To give one a figure, draw it in
   `tools/mockup/more_exercises.py` under the same name and run the export.
9. **Random workouts**: `random_workout.c` chooses the steps (tests: `test/random-test.c`).
   `workouts.c` has them as the workout `WORKOUT_RANDOM`, made anew each time it is opened.
10. **Sharing**: each app has symbolic links to `shared/`. `ALL_WORKOUTS` in an app's
   `app_config.h` says whether it has all exercises or only the 7-Minute Workout's; the figures
   in its `package.json` must match, and `tools/export-figures.py` writes them. JavaScript in
   `shared/js` can't `require` Clay (it looks from the real folder), so the app passes it on.

## Commands

Run them in the app's folder, `apps/7-min-workout` or `apps/work-it`.

```bash
# Build the app for all platforms
pebble build

# Clean build artifacts
pebble clean

# Install the app on specific emulator
pebble install --emulator basalt

# Screenshot the running emulator
pebble screenshot --scale 6 --no-open screenshot.png
```

If you need more information on the `pebble` command or a sub-command, append `--help`.

## Verify your work

After every change, build, install, look at the result and read the logs. Do not stop at a successful build.

```bash
pebble build
pebble install --emulator emery --logs   # streams APP_LOG output; Ctrl-C once the app is up
pebble screenshot --scale 6 --no-open screenshot.png   # then view screenshot.png
pebble emu-button click select                          # drive the app
pebble screenshot --scale 6 --no-open screenshot.png   # check the new state
```

`pebble logs --emulator emery` streams until Ctrl-C, so run it in a second terminal or in the background while you interact with the app, and stop it before moving on.

Only keep a connection open (`pebble logs`, `--logs`) while you actually need its output. On a physical watch (`--phone` / `--cloudpebble`), an open log stream keeps Bluetooth active and drains the battery of the watch and phone. Leave out `--logs` when you only need to install, and stop any log stream as soon as you have what you need.

Repeat with `--emulator <platform>` for each platform in `targetPlatforms` in package.json. Round displays (chalk, gabbro) and the smaller basalt/diorite/flint screens need their own check. The owner only has a Pebble Time 2, so the other platforms are only ever tested in the emulator.

### Headless Environments

If you're running in an environment without a window server (e.g., headless Linux, Docker, CI), you must add `--vnc` to **all commands that interact with the emulator**. This includes app installs, screenshots, button presses, and any `emu-*` commands:

```bash
pebble install --emulator basalt --vnc
pebble screenshot --vnc --scale 6 --no-open screenshot.png
pebble emu-button --emulator basalt --vnc click select
```

The `--vnc` flag enables a VNC-based display backend that doesn't require X11.

## Project Structure

```
apps/, shared/, tools/, test/ - see the table "Files" in README.md
notes/preferences.md - The owner's preferences, the same in every PET Projects app
design/mockups/      - Mockups of the screens, the figures and the settings page
tools/mockup/        - Scripts that draw the mockups: python3 tools/mockup/make.py design/mockups
                       (mockups 1 to 8), variations.py (9 to 11),
                       frame.py (12 and 13), square.py (14 to 17),
                       bar.py (18 to 21), plain.py (22 and 23),
                       moves.py (24 to 26, 28 and 29) and sideplank.py (27);
                       30 to 37 are made of screenshots of test builds (35 and 36: the whole
                       7-Minute Workout, moving; 37: a smaller clock bar on Pebble Time);
                       figures.py (38 to 42: all figures of the random workouts, by type, with their
                       number; 46: the two that are only in 7-Minute Advanced)
                       43 and 44 (test builds): changing the durations on the watch, in Work It; the owner
                       chose A of mockup 43, a screen before the workout
                       45 (a test build): long rests in Work It, as in Sworkit (30 s after every 5 exercises);
                       the owner chose A, a row of its own
                       47 (a test build) and 48: equipment in Work It (dumbbells, kettlebell, band; one band only, there are two now), on the watch
                       and on the phone
design/exercises.md  - The exercises of Work It's random workouts, as text, and how a workout is put together
```

## Lessons from all PET Projects apps

This section is the same in every PET Projects Pebble repo (3 Tasks, Dial
Timer, Notes++, 7 Min Workout and Work It, Carbon Weather). When you learn
something that applies to every app, add it here and copy the section to the
other repos.

### Releasing

- Give every build you send to the owner a new `version` in package.json
  (and package-lock.json). The Pebble app keeps an installed app whose
  version hasn't changed, so the owner goes on testing the old build.
- The Release action (`.github/workflows/release.yml`, the same in every
  PET Projects app) builds the .pbw and publishes the GitHub release
  v<version> with it. A session can start it:
  `gh api -X POST repos/anna-filou/<repo>/actions/workflows/release.yml/dispatches -f ref=<default branch>`
  (main; master in Carbon Weather).
  (In a repo with several apps, add `-f "inputs[app]=<folder in apps>"`;
  the release is then <folder>-v<version>.)
  Run it when the owner asks. After a batch of requested changes is done
  (on the default branch, with a new `version` and a `CHANGELOG-<version>.md`, which
  becomes the release notes), propose running it. It stops if v<version>
  is already released. Afterwards check the run (`actions/runs`), its
  warnings (the job's annotations and log), and that the release has the
  .pbw.

### App names

- An app installed from the Pebble store shows the store listing's "App
  name" in the watch's launcher, not `displayName` from package.json. The
  Pebble app builds the watch's entry for the app from the store's locker
  (`appName = title` in libpebble3 `database/entity/LockerEntry.kt`, in
  github.com/coredevices/mobileapp). `displayName` is used only for a
  sideloaded .pbw (the emulator, `pebble install --phone`, a .pbw opened on
  the phone), so the emulator never shows the store name.
- So the two names are not independent: make the store App name the name
  you want on the watch (short, as `displayName`), and put search words in
  the short description and description. Notes++ was first listed as
  "Notes++: Dictated Notes & Reminders", and the launcher showed all of it.

### Permissions (Pebble app on the phone)

- SDK 4.44 builds every app with `manifestVersion` 2, so the Pebble app
  checks permissions. Declare each one the app uses in `usesPermissions` in
  the `pebble` block of package.json, with a `reason` (a short sentence
  about what the app does with it). Then the Pebble app asks when the app is
  installed. An undeclared permission is only asked about when the app
  first uses it, and that first use fails, often silently: Notes++ lost its
  first timeline pin this way while the watch said "Reminder set".
- Check the built app with `unzip -p build/*.pbw appinfo.json`.
- The rules are in the SDK docs' plugins guide:
  https://developer.repebble.com/guides/plugins/preview.md, "Permissions".
  `Pebble.permissions.query(name)` (a Promise of "granted", "denied" or
  "prompt") tells the phone side where it stands.
- The Pebble app's source is public: github.com/coredevices/mobileapp
  (permissions in `libpebble3/.../permissions/`).

### Timeline

- There is no timeline web API any more. The phone side adds pins with
  `Pebble.insertTimelinePin(pin)` (local pins; needs the `Timeline`
  permission) and removes them with `Pebble.deleteTimelinePin(id)`.
  https://developer.repebble.com/guides/pebble-timeline/timeline-local-pins.md

### Official icons and animations

- Action bar icons: the "App Assets" page (see notes/preferences.md).
- System animations (the smiling star on "Done", sent, deleted, alarm...):
  the `pdc-sequence` example, github.com/pebble-examples/pdc-sequence (MIT).
  They are the same files as the watch's own (PebbleOS
  `pebble/resources/normal/snowy/images/animated_pdcs/`): vector frames, not
  GIFs. Add a `.pdc` as a `raw` resource and play it with
  `gdraw_command_sequence_*`. They are black lines with a white fill.
- To look like the watch's own result screens ("Alarm Deleted", "Snooze
  delay set"): show the animation on a coloured background (the system uses
  green for confirmations; Notes++ uses the lighter `GColorScreaminGreen` for
  contrast; white on black-and-white watches), with the text in
  `FONT_KEY_GOTHIC_28` on emery and gabbro and `FONT_KEY_GOTHIC_24_BOLD`
  elsewhere, and the 80x80 box 42 px from the top on emery. The sparkles fly
  up to 15 px above and 26 px right of the 80x80 box, so draw the frames in a
  layer larger than the box, or they are cut off. Time the frames with an
  `Animation` (duration `gdraw_command_sequence_get_total_duration`, frame
  from `gdraw_command_sequence_get_frame_by_elapsed`), not by counting
  timer calls, which runs slow, nor with `time_ms`, which jumps in the
  emulator. The system closes the screen when the animation ends (at least
  1 s), so about 1.5 s for the star. The system's layout is in
  PebbleOS `pebble/src/ui/dialogs/simple_dialog.c` and
  `pebble/src/shell/system_theme_style.c`; its screens are in
  `pebble/tests/unit/support/test_images/test_simple_dialog__*`.
- The watch's own icons (bell, alarm clock, timeline icons) are SVGs in
  github.com/coredevices/PebbleOS, `pebble/resources/normal/base/images/`
  (Apache 2.0). The 25x25 ones are drawn on a pixel grid: rendered 1:1 in a
  browser and made black on transparent, they become clean PNGs. Credit them
  in the README.

### Clock bar

- The strip at the top with the time in bold and the date in regular: large
  type (Gothic 24, 28 pixels high) on emery only. Smaller type on every other
  platform (Gothic 18; 22 pixels high on basalt, diorite and flint, 26 on
  round screens), or it is as large as the text under it. The code is
  `clock_strip.c` in 7 Min Workout's `shared/c`, and `STRIP_*` in Notes++'s
  `main.c`. 3 Tasks has the large one and runs on emery only.

### Settings page (Clay)

- Start every Clay settings page from `src/pkjs/page-style.js` in 3 Tasks or
  Dial Timer (in Notes++ the same rules are part 1 and 3 of
  `page-script.js`). Pass it to Clay as the custom function:
  `new Clay(clayConfig, pageStyle)`. It is a template: copy it whole.
- What it fixes: Clay pads every item in a section 0.75rem on each side, and
  each component's own style removes that padding again (selects, toggles,
  inputs, colours, sliders) with a rule of the same strength. In the Pebble
  app on the phone, Clay's main stylesheet can end up after those rules, so
  they lose and the items look nested twice, with tap highlights that stop
  short of the section's edges (Carbon Weather has the same fault). The
  template's rules are one class (or the form's id) stronger, so they win in
  any order. It also gives primary buttons (Save) black text on a lighter
  orange, for contrast.
- A custom component (such as `textarea.js`) that should span its section
  needs the same strength: `.section > .component.component-<name>
  { padding: 0; }`.
- Desktop browsers show the page correctly either way, so test the phone's
  order: dump the page (see "The emulator in a headless cloud session"),
  open it with Playwright, move the longest `<style>` to the end of `<head>`
  and check that `getComputedStyle` gives each `.section > .component` the
  padding it had before.

### The emulator in a headless cloud session

- If `pebble install` ends with `[Errno 111] Connection refused`, pypkjs
  could not listen on IPv6. Change `pywsgi.WSGIServer(("", self.port)` to
  `("127.0.0.1", self.port)` in the installed `pypkjs/runner/websocket.py`.
  A tooling problem, not an app problem.
- If an install fails with "Failed to find an available port", an old
  `qemu-pebble` is still running that `pebble kill` didn't stop: stop it by
  its process id.
- Touches arrive at (0, 0) whatever is tapped, so touch layouts can't be
  tapped in the emulator.
- Fake dictation: run `pebble transcribe --emulator emery --vnc "some text"`
  in the background, then start dictation in the app. Stop any earlier
  `pebble transcribe` first, or the next dictation hangs.
- The settings page can be driven with Playwright: set `BROWSER` to a script
  that receives the page's URL, then run `pebble emu-app-config`. The
  emulator wraps Clay pages in an iframe; the page itself is the URL's `#`
  part, with `$$RETURN_TO$$` replaced by the `return_to` parameter.
- The emulator's phone (pypkjs) makes timeline pins (DOWN from the watchface
  shows them) but has no permissions: everything is allowed.
- `pebble emu-app-config` gives `BROWSER` a local file whose refresh address
  holds the page; undo its HTML escapes (`&#x27;`, `&amp;`) before using it.
- If an install on diorite fails, try again: the emulator's transfer fails about every
  second time, whatever the version of the app.
- Only one emulator can run with `--vnc` at a time: `pebble kill` before the
  next platform.
- `pebble emu-bt-connection --connected no` does not cut the app off from
  the emulator's phone. Killing pypkjs stops buttons and screenshots too.
  To test "no answer from the phone", use a temporary build whose phone
  side doesn't answer.

## SDK Documentation

The full Pebble SDK documentation is available at https://developer.repebble.com.

An index of every page is at https://developer.repebble.com/llms.txt. Use it to discover what's available. Every page also has a Markdown version: append `.md` to any documentation URL to fetch plain Markdown instead of HTML (e.g. `https://developer.repebble.com/guides/events-and-services/buttons.md`). Prefer the `.md` form when reading docs.

Main Categories:
- Tutorials - Step-by-step learning (C watchface tutorial in 5 parts, advanced topics)
- Developer Guides - Comprehensive reference organized by topic

Key Sections:
- App Resources - Images, fonts, vector graphics, 256 resource limit
- User Interfaces - Layer hierarchy, TextLayer, MenuLayer, round vs rectangular displays
- Events & Services - Buttons, accelerometer, compass, health data, background workers
- Communication - Bluetooth AppMessage, PebbleKit JS/Android/iOS integration
- Graphics & Animations - Drawing APIs, property animations, vector graphics
- Debugging - App logs, GDB, common errors and solutions
- Best Practices - Multi-platform support, battery conservation, modular architecture
- Design & Interaction - Glance-first design, one-click actions, platform guidelines
- App Store Publishing - Submission requirements, assets, analytics

Key Entry Points:
- https://developer.repebble.com/tutorials/watchface-tutorial/part1 - C development start
- https://developer.repebble.com/guides/events-and-services/buttons - Button handling
- https://developer.repebble.com/guides/user-interfaces/layers - UI foundations

## Development Best Practices

- Whenever making changes, run `pebble screenshot --scale 6 --no-open screenshot.png` and view the screenshot to make sure it's what the user requested. If not, make more changes until it does what it's supposed to.

## Emulator Button Control

Control emulator buttons programmatically with `pebble emu-button`:

```bash
# Click a button (press and release)
pebble emu-button click select

# Long press (e.g., 2 seconds to exit app)
pebble emu-button click back --duration 2000

# Repeat clicks (e.g., scroll down 5 times)
pebble emu-button click down --repeat 5

# Faster repeat interval
pebble emu-button click up --repeat 3 --interval 100
```

**Actions:**
- `click` - Press then release (use `--duration` for long press)
- `push` - Hold button down (use `release` to let go)
- `release` - Release all buttons

**Buttons:** `back`, `up`, `select`, `down`

**Best Practices:**
- Use `click` for normal navigation and selection
- Use `click --duration 2000` for long press (e.g., back button to exit)
- Use `--repeat` to scroll through menus instead of multiple commands
- After making UI changes, take a screenshot to verify the result

## AI Interaction Guidelines

- When given an image of a watchface to replicate, describe the target watchface in precise detail. Note every visual element present, as well as size, alignment, font weight, spacing, and location.

## AI Code Review Guidelines

- Once you think you've fulfilled the user's request, ask yourself if you see any issues with the current screenshot, and if there are any differences between the screenshot and the reference image or the user's description. If so, fix them.
