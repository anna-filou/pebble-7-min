// A list under a clock strip. All of the app's lists are one of these.
#pragma once

#include <pebble.h>

typedef struct {
  Layer *strip;
  MenuLayer *menu;             // NULL while the list isn't open
} List;

// In the window's load and unload handlers:
void list_load(Window *window, List *list, MenuLayerCallbacks callbacks, int selected_row);
void list_unload(List *list);

// For the callbacks. "summary" is whether the row has a second line.
int16_t list_header_height(MenuLayer *menu, uint16_t section, void *context);
void list_draw_header(GContext *ctx, const Layer *cell, const char *text);
int16_t list_row_height(MenuLayer *menu, MenuIndex *index, bool summary);
