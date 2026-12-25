// Work It: random workouts, the built-in ones, and the owner's from the phone.
//
// This file has the first two lists: the types of random workouts and the other workouts, and
// then the minutes of a random workout. start_screen.c comes next, with the durations and the
// equipment (equipment_screen.c), and list.c is what all lists have in common. Everything else is in shared/, most of which 7 Min Workout uses too: workouts.c knows the
// workouts, random_workout.c makes the random ones, workout_screen.c runs one, figure.c draws
// the figures, and done_screen.c ends it.
//
// Inspired by 7-Minute+ by Ycleptic Studios.

#include <pebble.h>

#include "app.h"
#include "equipment_screen.h"
#include "list.h"
#include "start_screen.h"
#include "workouts.h"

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
  return list_row_height(menu, index, false);
}

static void prv_times_draw_header(GContext *ctx, const Layer *cell, uint16_t section,
                                  void *context) {
  list_draw_header(ctx, cell, random_workout_name(s_type));
}

static void prv_times_draw_row(GContext *ctx, const Layer *cell, MenuIndex *index, void *context) {
  char text[10];
  snprintf(text, sizeof(text), "%d min", s_minutes[index->row]);
  menu_cell_basic_draw(ctx, cell, text, NULL, NULL);
}

static void prv_times_select(MenuLayer *menu, MenuIndex *index, void *context) {
  workouts_set_random(s_type, s_minutes[index->row]);
  start_screen_open(WORKOUT_RANDOM);
}

static void prv_times_load(Window *window) {
  int row = 0;
  while (row + 1 < (int)ARRAY_LENGTH(s_minutes) && s_minutes[row] < workouts_random_minutes()) {
    row++;
  }
  list_load(window, &s_times, (MenuLayerCallbacks) {
    .get_num_rows = prv_times_rows,
    .get_header_height = list_header_height,
    .get_cell_height = prv_times_row_height,
    .draw_header = prv_times_draw_header,
    .draw_row = prv_times_draw_row,
    .select_click = prv_times_select,
  }, row);
}

static void prv_times_unload(Window *window) {
  list_unload(&s_times);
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
  return list_row_height(menu, index, index->section == SECTION_OTHER);
}

static void prv_workouts_draw_header(GContext *ctx, const Layer *cell, uint16_t section,
                                     void *context) {
  list_draw_header(ctx, cell, section == SECTION_RANDOM ? "Random workout" : "Other workouts");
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
    start_screen_open(index->row);
  }
}

static void prv_workouts_load(Window *window) {
  list_load(window, &s_workouts, (MenuLayerCallbacks) {
    .get_num_sections = prv_workouts_sections,
    .get_num_rows = prv_workouts_rows,
    .get_header_height = list_header_height,
    .get_cell_height = prv_workouts_row_height,
    .draw_header = prv_workouts_draw_header,
    .draw_row = prv_workouts_draw_row,
    .select_click = prv_workouts_select,
  }, 0);
}

static void prv_workouts_unload(Window *window) {
  list_unload(&s_workouts);
}

// The phone sent new settings or workouts.
static void prv_changed(void) {
  if (s_workouts.menu) {
    menu_layer_reload_data(s_workouts.menu);
  }
  start_screen_refresh();
  equipment_screen_refresh();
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
