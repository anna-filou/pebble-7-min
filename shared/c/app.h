// What both apps do when they start and stop: read the settings, listen to the phone, and
// keep the clock on the screen right.
#pragma once

#include "app_config.h"

// Call before opening the first window. "changed" is called when new settings or workouts
// arrive from the phone; it may be NULL.
void app_start(void (*changed)(void));
void app_stop(void);

#if ALL_WORKOUTS
// Tells the phone the durations and the equipment that were set on the watch.
void app_send_settings(void);
#endif
