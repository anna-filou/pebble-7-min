// Random workouts: which exercises, in which order. No Pebble code here, so it can be tested
// on its own (test/random-test.c).
#pragma once

typedef enum { SIDE_NONE = 0, SIDE_LEFT = 1, SIDE_RIGHT = 2 } Side;

// What a workout can train. Full body takes turns between the four after it.
typedef enum {
  FULL_BODY, UPPER_BODY, LOWER_BODY, CORE, CARDIO, STRETCHING, TYPE_COUNT,
  NONE  // never in a random workout
} WorkoutType;

#define MAX_RANDOM_STEPS 120  // 30 minutes of 15 seconds each, without rests

typedef struct {
  unsigned char id;    // its place in exercise_list.h
  unsigned char side;
} RandomStep;

const char *random_workout_name(WorkoutType type);

// How many exercises come closest to a number of minutes, with a rest between them.
int random_workout_count(int minutes, int exercise_seconds, int rest_seconds);

// Chooses "count" steps with rand(). An exercise with two sides takes two, left and right.
// None comes back before all of its type have been used.
void random_workout_choose(WorkoutType type, int count, RandomStep *steps);
