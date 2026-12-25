// The list with what the owner of the watch has: switches that add exercises to the random
// workouts. Opened from start_screen.c.
#pragma once

#include <stddef.h>

void equipment_screen_open(void);

// Writes what is switched on ("Dumbbells"), or "None".
void equipment_screen_write(char *text, size_t size);

// New settings may have come from the phone: draws the list again, if it is open.
void equipment_screen_refresh(void);
