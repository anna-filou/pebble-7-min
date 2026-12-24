// Work It: random workouts, the built-in ones, and the owner's from the phone.
//
// This file has the two lists under a clock strip: the first one with the types of random
// workouts and the other workouts, and then the one with the minutes of a random workout.
// Everything else is in shared/, most of which 7 Min Workout uses too: workouts.c knows the
// workouts, random_workout.c makes the random ones, workout_screen.c runs one, figure.c draws
// the figures, and done_screen.c ends it.
//
// Inspired by 7-Minute+ by Ycleptic Studios.

#include <pebble.h>

#include "app.h"
#include "clock_strip.h"
#include "workout_screen.h"
#include "workouts.h"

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
// A list
// ---------------------------------------------------------------------------

#define LARGE (PBL_DISPLAY_WIDTH >= 200)
#define HEADER_FONT (LARGE ? FONT_KEY_GOTHIC_18 : FONT_KEY_GOTHIC_14)
#define HEADER_HEIGHT (LARGE ? 28 : 22)
#define HEADER_LEFT PBL_IF_ROUND_ELSE(0, LARGE ? 10 : 5)  // in line with the rows' text
#define ROW_HEIGHT (LARGE ? 40 : 36)
#define ROW_HEIGHT_SUMMARY (LARGE ? 56 : 44)
// On round screens, the selected row is in the middle and higher.
#define ROW_HEIGHT_ROUND 36
#define ROW_HEIGHT_ROUND_SELECTED 60

typedef struct {
  Layer *strip;
  MenuLayer *menu;             // NULL while the list isn't open
} List;

static int16_t prv_header_height(MenuLayer *menu, uint16_t section, void *context) {
  return HEADER_HEIGHT;
}

static void prv_draw_header_text(GContext *ctx, const Layer *cell, const char *text) {
  const GRect bounds = layer_get_bounds(cell);
  graphics_context_set_text_color(ctx, GColorBlack);
  graphics_draw_text(ctx, text, fonts_get_system_font(HEADER_FONT),
                     GRect(HEADER_LEFT, 1, bounds.size.w - HEADER_LEFT, bounds.size.h),
                     GTextOverflowModeTrailingEllipsis,
                     PBL_IF_ROUND_ELSE(GTextAlignmentCenter, GTextAlignmentLeft), NULL);
}

static int16_t prv_row_height(MenuLayer *menu, MenuIndex *index, bool summary) {
  return PBL_IF_ROUND_ELSE(
      menu_layer_is_index_selected(menu, index) ? ROW_HEIGHT_ROUND_SELECTED : ROW_HEIGHT_ROUND,
      summary ? ROW_HEIGHT_SUMMARY : ROW_HEIGHT);
}

static void prv_list_load(Window *window, List *list, MenuLayerCallbacks callbacks,
                          int selected_row) {
  Layer *root = window_get_root_layer(window);
  const GRect bounds = layer_get_bounds(root);

  list->menu = menu_layer_create(GRect(0, CLOCK_STRIP_HEIGHT, bounds.size.w,
                                       bounds.size.h - CLOCK_STRIP_HEIGHT));
  menu_layer_set_callbacks(list->menu, NULL, callbacks);
  menu_layer_set_highlight_colors(list->menu, GColorBlack, GColorWhite);
  menu_layer_set_click_config_onto_window(list->menu, window);
  menu_layer_set_selected_index(list->menu, MenuIndex(0, selected_row), MenuRowAlignCenter, false);
  layer_add_child(root, menu_layer_get_layer(list->menu));

  list->strip = layer_create(GRect(0, 0, bounds.size.w, CLOCK_STRIP_HEIGHT));
  layer_set_update_proc(list->strip, prv_draw_strip);
  layer_add_child(root, list->strip);
}

static void prv_list_unload(List *list) {
  menu_layer_destroy(list->menu);
  list->menu = NULL;
  layer_destroy(list->strip);
}

// ---------------------------------------------------------------------------
// The minutes of a random workout
// ---------------------------------------------------------------------------

static const int s_minutes[] = { 5, 10, 20, 30, 45, 60 };

static List s_times;
static WorkoutType s_type;

static uint16_t prv_times_rows(MenuLayer *menu, uint16_t section, void *context) {
  return ARRAY_LENGTH(s_minutes);
}

static int16_t prv_times_row_height(MenuLayer *menu, MenuIndex *index, void *context) {
  return prv_row_height(menu, index, false);
}

static void prv_times_draw_header(GContext *ctx, const Layer *cell, uint16_t section,
                                  void *context) {
  prv_draw_header_text(ctx, cell, random_workout_name(s_type));
}

static void prv_times_draw_row(GContext *ctx, const Layer *cell, MenuIndex *index, void *context) {
  char text[10];
  snprintf(text, sizeof(text), "%d min", s_minutes[index->row]);
  menu_cell_basic_draw(ctx, cell, text, NULL, NULL);
}

static void prv_times_select(MenuLayer *menu, MenuIndex *index, void *context) {
  workouts_set_random(s_type, s_minutes[index->row]);
  workout_screen_open(WORKOUT_RANDOM);
}

static void prv_times_load(Window *window) {
  int row = 0;
  while (row + 1 < (int)ARRAY_LENGTH(s_minutes) && s_minutes[row] < workouts_random_minutes()) {
    row++;
  }
  prv_list_load(window, &s_times, (MenuLayerCallbacks) {
    .get_num_rows = prv_times_rows,
    .get_header_height = prv_header_height,
    .get_cell_height = prv_times_row_height,
    .draw_header = prv_times_draw_header,
    .draw_row = prv_times_draw_row,
    .select_click = prv_times_select,
  }, row);
}

static void prv_times_unload(Window *window) {
  prv_list_unload(&s_times);
  window_destroy(window);
}

static void prv_times_open(WorkoutType type) {
  s_type = type;
  Window *window = window_create();
  window_set_window_handlers(window, (WindowHandlers) {
    .load = prv_times_load,
    .unload = prv_times_unload,
  });
  window_stack_push(window, true);
}

// ---------------------------------------------------------------------------
// The first list
// ---------------------------------------------------------------------------

enum { SECTION_RANDOM, SECTION_OTHER, SECTION_COUNT };

static List s_workouts;

static uint16_t prv_workouts_sections(MenuLayer *menu, void *context) {
  return SECTION_COUNT;
}

static uint16_t prv_workouts_rows(MenuLayer *menu, uint16_t section, void *context) {
  return section == SECTION_RANDOM ? TYPE_COUNT : workouts_count();
}

static int16_t prv_workouts_row_height(MenuLayer *menu, MenuIndex *index, void *context) {
  return prv_row_height(menu, index, index->section == SECTION_OTHER);
}

static void prv_workouts_draw_header(GContext *ctx, const Layer *cell, uint16_t section,
                                     void *context) {
  prv_draw_header_text(ctx, cell, section == SECTION_RANDOM ? "Random workout" : "Other workouts");
}

static void prv_workouts_draw_row(GContext *ctx, const Layer *cell, MenuIndex *index,
                                  void *context) {
  if (index->section == SECTION_RANDOM) {
    menu_cell_basic_draw(ctx, cell, random_workout_name(index->row), NULL, NULL);
    return;
  }
  WorkoutInfo info;
  workouts_get_info(index->row, &info);
  menu_cell_basic_draw(ctx, cell, info.name, info.summary, NULL);
}

static void prv_workouts_select(MenuLayer *menu, MenuIndex *index, void *context) {
  if (index->section == SECTION_RANDOM) {
    prv_times_open(index->row);
  } else {
    workout_screen_open(index->row);
  }
}

static void prv_workouts_load(Window *window) {
  prv_list_load(window, &s_workouts, (MenuLayerCallbacks) {
    .get_num_sections = prv_workouts_sections,
    .get_num_rows = prv_workouts_rows,
    .get_header_height = prv_header_height,
    .get_cell_height = prv_workouts_row_height,
    .draw_header = prv_workouts_draw_header,
    .draw_row = prv_workouts_draw_row,
    .select_click = prv_workouts_select,
  }, 0);
}

static void prv_workouts_unload(Window *window) {
  prv_list_unload(&s_workouts);
}

// The phone sent new settings or workouts.
static void prv_changed(void) {
  if (s_workouts.menu) {
    menu_layer_reload_data(s_workouts.menu);
  }
}

int main(void) {
  srand(time(NULL));
  app_start(prv_changed);
#if defined(PBL_TOUCH)
  app_touch_navigation_enable(true);  // taps and swipes drive the lists
#endif

  Window *window = window_create();
  window_set_window_handlers(window, (WindowHandlers) {
    .load = prv_workouts_load,
    .unload = prv_workouts_unload,
  });
  window_stack_push(window, true);

  app_event_loop();

  window_destroy(window);
  app_stop();
}
