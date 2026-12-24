// Work It: a list of workouts, the built-in ones and the owner's from the phone.
//
// This file has the list under a clock strip. Everything else is in shared/, which
// 7 Min Workout uses too: workouts.c knows the workouts, workout_screen.c runs one, figure.c
// draws the figures, and done_screen.c ends it.
//
// Inspired by 7-Minute+ by Ycleptic Studios.

#include <pebble.h>

#include "app.h"
#include "clock_strip.h"
#include "workout_screen.h"
#include "workouts.h"

static Window *s_window;
static Layer *s_strip;
static MenuLayer *s_menu;

// ---------------------------------------------------------------------------
// The clock strip
// ---------------------------------------------------------------------------

static void prv_draw_strip(Layer *layer, GContext *ctx) {
  const GRect bounds = layer_get_bounds(layer);
  graphics_context_set_fill_color(ctx, GColorWhite);
  graphics_fill_rect(ctx, bounds, 0, GCornerNone);
  // Lower on round screens, where the screen is wider.
  const int down = PBL_IF_ROUND_ELSE(2, 0);
  clock_strip_draw(ctx, GRect(0, down, bounds.size.w, bounds.size.h - down), GColorBlack, NULL);

  // A thin line along the bottom, so the strip stands apart from what is under it.
  graphics_context_set_fill_color(ctx, GColorBlack);
  graphics_fill_rect(ctx, GRect(0, bounds.size.h - 1, bounds.size.w, 1), 0, GCornerNone);
}

// ---------------------------------------------------------------------------
// The list
// ---------------------------------------------------------------------------

static uint16_t prv_menu_rows(MenuLayer *menu, uint16_t section, void *context) {
  return workouts_count();
}

static void prv_menu_draw_row(GContext *ctx, const Layer *cell, MenuIndex *index, void *context) {
  WorkoutInfo info;
  workouts_get_info(index->row, &info);
  menu_cell_basic_draw(ctx, cell, info.name, info.summary, NULL);
}

static void prv_menu_select(MenuLayer *menu, MenuIndex *index, void *context) {
  workout_screen_open(index->row);
}

static void prv_load(Window *window) {
  Layer *root = window_get_root_layer(window);
  const GRect bounds = layer_get_bounds(root);

  s_strip = layer_create(GRect(0, 0, bounds.size.w, CLOCK_STRIP_HEIGHT));
  layer_set_update_proc(s_strip, prv_draw_strip);
  layer_add_child(root, s_strip);

  s_menu = menu_layer_create(GRect(0, CLOCK_STRIP_HEIGHT, bounds.size.w, bounds.size.h - CLOCK_STRIP_HEIGHT));
  menu_layer_set_callbacks(s_menu, NULL, (MenuLayerCallbacks) {
    .get_num_rows = prv_menu_rows,
    .draw_row = prv_menu_draw_row,
    .select_click = prv_menu_select,
  });
  menu_layer_set_highlight_colors(s_menu, GColorBlack, GColorWhite);
  menu_layer_set_click_config_onto_window(s_menu, window);
  layer_add_child(root, menu_layer_get_layer(s_menu));
}

static void prv_unload(Window *window) {
  menu_layer_destroy(s_menu);
  s_menu = NULL;
  layer_destroy(s_strip);
  s_strip = NULL;
}

// The phone sent new settings or workouts.
static void prv_changed(void) {
  if (s_menu) {
    menu_layer_reload_data(s_menu);
  }
}

int main(void) {
  app_start(prv_changed);
#if defined(PBL_TOUCH)
  app_touch_navigation_enable(true);  // taps and swipes drive the list
#endif

  s_window = window_create();
  window_set_window_handlers(s_window, (WindowHandlers) {
    .load = prv_load,
    .unload = prv_unload,
  });
  window_stack_push(s_window, true);

  app_event_loop();

  window_destroy(s_window);
  app_stop();
}
