// The strip with the time and the date, at the top of the list and of a workout.
#pragma once

#include <pebble.h>

// Large type only on Pebble Time 2: on the smaller screens it would be as large as the text
// under it.
#define CLOCK_STRIP_LARGE PBL_IF_ROUND_ELSE(false, PBL_DISPLAY_WIDTH >= 200)
#define CLOCK_STRIP_HEIGHT PBL_IF_ROUND_ELSE(26, CLOCK_STRIP_LARGE ? 28 : 22)

// Draws the time in bold and the date ("/ TUE 15") in the regular weight, centred in the box.
// With "right", the time is on the left and this text on the right, instead of the date. Round
// screens always show the time alone, smaller, in the middle.
void clock_strip_draw(GContext *ctx, GRect box, GColor text_color, const char *right);
