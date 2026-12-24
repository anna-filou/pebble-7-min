// 7 Min Workout: one workout and no menu. It opens paused at the first exercise, so SELECT
// starts it at once.
//
// Everything else is in shared/, which Work It uses too: workouts.c knows the workouts,
// workout_screen.c runs one, figure.c draws the figures, and done_screen.c ends it.
//
// Inspired by 7-Minute+ by Ycleptic Studios.

#include <pebble.h>

#include "app.h"
#include "workout_screen.h"
#include "workouts.h"

int main(void) {
  app_start(NULL);
  workout_screen_open(WORKOUT_7_MINUTE);
  app_event_loop();
  app_stop();
}
