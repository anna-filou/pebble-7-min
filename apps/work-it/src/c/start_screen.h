// The screen before a workout: "Start", and the durations of the exercises and the rests, which
// can be changed here.
//
// For random and built-in workouts, these are the settings that the phone has too. The owner's
// own workouts have their own durations. Changing those counts only until this screen is left.
#pragma once

void start_screen_open(int workout);

// Call when new settings or workouts have arrived from the phone.
void start_screen_refresh(void);
