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
} Exercise;

typedef struct {
  char name[NAME_BYTES];
  char summary[NAME_BYTES];    // "12 exercises", "5 exercises, 4 min"
} WorkoutInfo;

// Reads what is stored on the watch. Call once, at the start.
void workouts_init(void);
void workouts_deinit(void);

#define WORKOUT_7_MINUTE 0  // the first workout, in both apps
#define WORKOUT_RANDOM -1   // the one that workouts_set_random describes

int workouts_count(void);   // without the random one
void workouts_get_info(int workout, WorkoutInfo *info);
// Copies the workout's exercises (up to MAX_EXERCISES) and returns how many there are.
// WORKOUT_RANDOM has other exercises each time.
int workouts_get_exercises(int workout, Exercise *exercises);
// The name as shown, with its side ("Side plank, left"), in NAME_BYTES bytes.
void workouts_write_name(const Exercise *exercise, char *name);

#if ALL_WORKOUTS
// What WORKOUT_RANDOM is: its type, and about how many minutes it takes.
void workouts_set_random(WorkoutType type, int minutes);
// The minutes it was set to last, also before the app was closed.
int workouts_random_minutes(void);
#endif

int workouts_rest_seconds(void);
// Whether the time and the time left are above a workout, while it is paused or running.
bool workouts_show_clock(bool paused);
bool workouts_show_bar(void);      // the countdown as a bar, not as a frame or ring
bool workouts_show_progress(void); // how much of the whole workout is done
GColor workouts_color(void);       // of the countdown during an exercise
bool workouts_show_seconds(void);  // the seconds left in the exercise, not the time left in all
bool workouts_move_paused(void);   // figures keep moving during a pause

// New settings from the phone. Returns whether anything changed.
bool workouts_receive(DictionaryIterator *message);
