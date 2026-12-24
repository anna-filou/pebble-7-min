// The workout itself: get ready, work, rest, pause, and "Done" at the end.
#pragma once

// Opens a workout from the list (its number in workouts.h) and starts it.
void workout_screen_open(int workout);

// Shows new settings, if a workout is open.
void workout_screen_refresh(void);
