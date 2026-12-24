// 7 Min Workout: a circuit of exercises with a moving figure and a large name for each.
//
// This file has the list of workouts under a clock strip, and the messages from the phone.
// workouts.c knows the workouts, workout_screen.c runs one, figure.c draws the figures, and
// done_screen.c ends it.
//
// Inspired by 7-Minute+ by Ycleptic Studios.

#include <pebble.h>

#include "clock_strip.h"
#include "workout_screen.h"
#include "workouts.h"

// The settings from the phone: all workouts in one message (MAX_CUSTOM_BYTES in workouts.c)
// and three numbers.
#define INBOX_SIZE 3200
#define OUTBOX_SIZE 16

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

// Draws the screen that is open again, with the new time.
static void prv_minute_tick(struct tm *tick_time, TimeUnits units_changed) {
  Window *window = window_stack_get_top_window();
  if (window) {
    layer_mark_dirty(window_get_root_layer(window));
  }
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

// ---------------------------------------------------------------------------
// App start and stop
// ---------------------------------------------------------------------------

static void prv_inbox_received(DictionaryIterator *message, void *context) {
  // A running workout has its own copy, so a change only shows in the list.
  if (workouts_receive(message) && s_menu) {
    menu_layer_reload_data(s_menu);
  }
}

static void prv_inbox_dropped(AppMessageResult reason, void *context) {
  APP_LOG(APP_LOG_LEVEL_WARNING, "Message from the phone dropped: %d", (int)reason);
}

static void prv_init(void) {
  workouts_init();

  app_message_register_inbox_received(prv_inbox_received);
  app_message_register_inbox_dropped(prv_inbox_dropped);
  app_message_open(INBOX_SIZE, OUTBOX_SIZE);

#if defined(PBL_TOUCH)
  app_touch_navigation_enable(true);  // taps and swipes drive the list
#endif

  s_window = window_create();
  window_set_window_handlers(s_window, (WindowHandlers) {
    .load = prv_load,
    .unload = prv_unload,
  });
  window_stack_push(s_window, true);

  tick_timer_service_subscribe(MINUTE_UNIT, prv_minute_tick);
}

static void prv_deinit(void) {
  tick_timer_service_unsubscribe();
  window_destroy(s_window);
  workouts_deinit();
}

int main(void) {
  prv_init();
  app_event_loop();
  prv_deinit();
}
