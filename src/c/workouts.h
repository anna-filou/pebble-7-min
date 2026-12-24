// The workouts: Classic and Advanced, which are built in, and the owner's own ones, which
// the phone sends and the watch keeps.
#pragma once

#include <pebble.h>

#define MAX_EXERCISES 30       // in one workout; the same limit as in src/pkjs/custom.js
#define NAME_BYTES 40          // longest name on the watch, with the closing 0

typedef struct {
  char name[NAME_BYTES];       // as shown, with its side ("Side plank, left")
  uint32_t figure;             // resource id of its animation; 0 if it has none
  bool mirror;                 // the figure faces the other way (the right side)
  uint16_t seconds;
} Exercise;

typedef struct {
  char name[NAME_BYTES];
  char summary[NAME_BYTES];    // "12 exercises, 8 min"
  uint16_t minutes;            // work and rests, rounded
  uint8_t count;               // number of exercises
} WorkoutInfo;

// Reads what is stored on the watch. Call once, at the start.
void workouts_init(void);
void workouts_deinit(void);

int workouts_count(void);
void workouts_get_info(int workout, WorkoutInfo *info);
// Copies the workout's exercises (up to MAX_EXERCISES) and returns how many there are.
int workouts_get_exercises(int workout, Exercise *exercises);

int workouts_rest_seconds(void);
int workouts_ready_seconds(void);

// New settings from the phone. Returns whether anything changed.
bool workouts_receive(DictionaryIterator *message);
