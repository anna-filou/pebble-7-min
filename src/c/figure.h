// A moving figure: loads one exercise's animation, fits it into the space there is on the
// screen, and draws the frame for a given moment.
#pragma once

#include <pebble.h>

typedef struct Figure Figure;

// How far a figure may reach at a height on the screen: sets the first and the last x it
// may cover in row y. Returns false if the row is not for the figure at all.
typedef bool (*FigureRoomFunc)(int y, int *left, int *right);

// Loads the animation and makes it as large as fits between top and bottom. "mirror" turns
// it around, for the other side. "white" makes it white on black. NULL if there is not enough
// memory or no room.
Figure *figure_create(uint32_t resource_id, bool mirror, bool white, int top, int bottom,
                      FigureRoomFunc room);
void figure_destroy(Figure *figure);

// How long the movement takes, in milliseconds.
uint32_t figure_duration(const Figure *figure);
// The frame to show after this many milliseconds. The animation repeats.
GDrawCommandFrame *figure_frame_at(const Figure *figure, uint32_t elapsed_ms);
void figure_draw(GContext *ctx, const Figure *figure, GDrawCommandFrame *frame);
