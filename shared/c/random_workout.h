// Random workouts: which exercises, in which order. No Pebble code here, so it can be tested
// on its own (test/random-test.c).
#pragma once

#include <stdbool.h>

typedef enum { SIDE_NONE = 0, SIDE_LEFT = 1, SIDE_RIGHT = 2 } Side;

// Whether an exercise is done on the left and then on the right. Each side takes as long as
// another exercise, or half of that.
typedef enum { ONE_SIDE = 0, TWO_SIDES, TWO_HALVES } Sides;

// What a workout can train. Full body takes turns between the four after it.
typedef enum {
  FULL_BODY, UPPER_BODY, LOWER_BODY, CORE, CARDIO, STRETCHING, TYPE_COUNT,
  NONE  // never in a random workout
} WorkoutType;

// What an exercise needs (with two of them, either will do). Bits, so a number can also say what
// the owner of the watch has. The numbers are the same in config.js.
#define EQUIPMENT_NONE 0
#define EQUIPMENT_DUMBBELLS 1
#define EQUIPMENT_KETTLEBELL 2
#define EQUIPMENT_SHORT_BAND 4  // exercise bands: a loop around the legs,
#define EQUIPMENT_LONG_BAND 8   // and one to stand on, as long as the arms can stretch it
#define EQUIPMENT_NO_BODYWEIGHT 16  // only exercises that use one of those above

#define MAX_RANDOM_STEPS 240  // 60 minutes of 15 seconds each, without rests

typedef struct {
  unsigned char id;    // its place in exercise_list.h
  unsigned char side;
  bool half;           // takes half as long
} RandomStep;

const char *random_workout_name(WorkoutType type);

// How many exercises come closest to a number of minutes, with a rest between them.
int random_workout_count(int minutes, int exercise_seconds, int rest_seconds);

// Chooses steps with rand() that take as long as "count" exercises, and returns how many there
// are (at most MAX_RANDOM_STEPS). An exercise with two sides takes two steps, left and right.
// None comes back before all of its type have been used. "equipment" is what there is; exercises
// that need something else are left out. Without bodyweight exercises, full body leaves out the
// types that have no others. One type alone uses them anyway if it has fewer than two others.
int random_workout_choose(WorkoutType type, int equipment, int count, RandomStep *steps);

// All equipment that exercises of a type can use.
int random_workout_equipment(WorkoutType type);
