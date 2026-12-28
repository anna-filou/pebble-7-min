// The workouts: the ones that are built in, the owner's own ones, which the phone sends and
// the watch keeps, and random ones.
#pragma once

#include <pebble.h>

#include "app_config.h"
#include "random_workout.h"

#define MAX_CUSTOM_EXERCISES 30  // in one workout; the same limit as in shared/js/custom.js
#define MAX_EXERCISES (ALL_WORKOUTS ? MAX_RANDOM_STEPS : MAX_CUSTOM_EXERCISES)
#define NAME_BYTES 40          // longest name on the watch, with the closing 0

// Small, because a long random workout has many. The names of the owner's own exercises stay
// valid until workouts_get_exercises is called again.
typedef struct {
  const char *name;            // without its side
  uint32_t figure;             // resource id of its animation; 0 if it has none
  uint16_t seconds;
  uint8_t side;                // on the right side, the figure faces the other way
  bool long_rest;              // the rest before it can be a long one
  bool skipped;                // with the button, so it doesn't count
} Exercise;

typedef struct {
  char name[NAME_BYTES];
  char summary[NAME_BYTES];    // "12 exercises", "5 exercises, 4 min"
  // Only of the owner's own workouts, or else 0:
  int count;                   // how many exercises
  int seconds;                 // of all exercises together, without the rests
  int each;                    // of every exercise; 0 if they aren't all equally long
  int long_rests;              // how many of its rests are long
} WorkoutInfo;

// In seconds, except the last one.
typedef struct {
  int exercise;
  int rest;                    // between exercises; 0: none
  int long_rest;               // instead of a normal rest, now and then; 0: none
  int long_rest_every;         // after how many exercises. Two sides count as one.
} Durations;

// Reads what is stored on the watch. Call once, at the start.
void workouts_init(void);
void workouts_deinit(void);

#define WORKOUT_7_MINUTE 0  // the first workout, in both apps
#define WORKOUT_RANDOM -1   // the one that workouts_set_random describes

int workouts_count(void);   // without the random one
void workouts_get_info(int workout, WorkoutInfo *info);
// Copies the workout's exercises (up to MAX_EXERCISES) and returns how many there are.
// WORKOUT_RANDOM has other exercises each time, and spares after them, for when one is skipped:
// "with_spares" is how many there are then.
int workouts_get_exercises(int workout, Exercise *exercises, int *with_spares);
// Whether they are the left and the right side of one exercise.
bool workouts_is_other_side(const Exercise *exercise, const Exercise *before);
// Places the long rests again, after exercises were skipped.
void workouts_mark_long_rests(Exercise *exercises, int count);
// If this place has the left side of an exercise, puts a later one without sides there instead. For
// the end of a random workout, when there is only time for one side.
void workouts_avoid_sides(Exercise *exercises, int at, int count);
// The name as shown, with its side ("Side plank, left"), in NAME_BYTES bytes.
void workouts_write_name(const Exercise *exercise, char *name);

#if ALL_WORKOUTS
// What WORKOUT_RANDOM is: its type, and about how many minutes it takes.
void workouts_set_random(WorkoutType type, int minutes);
// The minutes it was set to last, also before the app was closed.
int workouts_random_minutes(void);

// Whether a workout gets long rests, if they are set. The built-in ones don't.
bool workouts_can_have_long_rests(int workout);

// What the owner of the watch has for the random workouts (EQUIPMENT_... in random_workout.h),
// and which of it can make a difference in a workout.
int workouts_equipment(void);
int workouts_possible_equipment(int workout);

// New settings from the watch, not from the phone. app_send_settings (app.h) tells the phone.
void workouts_set_durations(Durations durations);
void workouts_set_equipment(int equipment);
// Whether the phone doesn't have them yet. Until then, its old ones are ignored.
bool workouts_unsent(void);
#endif

// Makes the exercises of the owner's own workouts "to" / "from" times as long, until the next
// call. It isn't stored.
void workouts_stretch(int to, int from);
// The minutes of one of the owner's workouts with its rests, if it is stretched like that.
int workouts_minutes(const WorkoutInfo *info, int to, int from);

Durations workouts_durations(void);
// Whether the rest before an exercise is longer than a normal one, and how long it is.
bool workouts_rest_is_long(const Exercise *exercise);
int workouts_rest_before(const Exercise *exercise);
// Whether the time and the time left are above a workout, while it is paused or running.
bool workouts_show_clock(bool paused);
bool workouts_show_bar(void);      // the countdown as a bar, not as a frame or ring
bool workouts_show_progress(void); // how much of the whole workout is done
GColor workouts_color(void);       // of the countdown during an exercise
bool workouts_show_seconds(void);  // the seconds left in the exercise, not the time left in all
bool workouts_move_paused(void);   // figures keep moving during a pause

// New settings from the phone. Returns whether anything changed.
bool workouts_receive(DictionaryIterator *message);
