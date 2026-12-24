// The workouts: the two that are built in, and the owner's own ones, which
// the phone sends and the watch keeps.
#pragma once

#include <pebble.h>

#define MAX_EXERCISES 30       // in one workout; the same limit as in shared/js/custom.js
#define NAME_BYTES 40          // longest name on the watch, with the closing 0

typedef struct {
  char name[NAME_BYTES];       // as shown, with its side ("Side plank, left")
  uint32_t figure;             // resource id of its animation; 0 if it has none
  bool mirror;                 // the figure faces the other way (the right side)
  uint16_t seconds;
} Exercise;

typedef struct {
  char name[NAME_BYTES];
  char summary[NAME_BYTES];    // "12 exercises", "5 exercises, 4 min"
} WorkoutInfo;

// Reads what is stored on the watch. Call once, at the start.
void workouts_init(void);
void workouts_deinit(void);

#define WORKOUT_7_MINUTE 0  // the first workout, in both apps

int workouts_count(void);
void workouts_get_info(int workout, WorkoutInfo *info);
// Copies the workout's exercises (up to MAX_EXERCISES) and returns how many there are.
int workouts_get_exercises(int workout, Exercise *exercises);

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
