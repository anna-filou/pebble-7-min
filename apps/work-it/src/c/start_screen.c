#include "start_screen.h"

#include <pebble.h>

#include "app.h"
#include "equipment_screen.h"
#include "list.h"
#include "workout_screen.h"
#include "workouts.h"

enum {
  ROW_START,
  ROW_EQUIPMENT,               // only for random workouts that can use some
  ROW_EXERCISE, ROW_REST,
  ROW_LONG_REST,               // not for the built-in workouts
  ROW_COUNT,
  LONG_REST_EVERY              // has no row; it is chosen after the long rest
};

static int s_workout;
static WorkoutInfo s_info;
// The exercises of the owner's own workout are "to" / "from" times as long as on the phone.
static int s_to;
static int s_from;

static Window *s_window;
static List s_list;

static bool prv_is_custom(void) {
  return s_info.count > 0;
}

// Its exercises aren't all equally long, so they get longer or shorter together.
static bool prv_is_mixed(void) {
  return prv_is_custom() && s_info.each == 0;
}

static void prv_stretch(int to, int from) {
  s_to = to;
  s_from = from;
  workouts_stretch(to, from);
}

// Shorter on the narrow screens, where the list would cut them off.
#define MIXED_NAME (PBL_DISPLAY_WIDTH >= 200 ? "Exercise durations" : "Durations")
#define LONG_REST_TEXT (PBL_DISPLAY_WIDTH >= 200 ? "%d sec every %d exercises" : "%d sec, every %d")

// ---------------------------------------------------------------------------
// The list of durations to choose from
// ---------------------------------------------------------------------------

// The same ones as on the phone (config.js), up to 60.
static const int s_exercise_seconds[] = { 15, 20, 30, 40, 45, 50, 60, 90, 120 };
#define SETTING_COUNT 7        // the last ones are only for the owner's own workouts
static const int s_rest_seconds[] = { 0, 5, 10, 15, 20, 30, 45, 60 };
static const int s_long_rest_seconds[] = { 0, 15, 20, 30, 45, 60, 90, 120 };
static const int s_every[] = { 2, 3, 4, 5, 6, 8, 10 };
static const int s_percents[] = { 50, 75, 100, 125, 150, 200 };

static List s_values_list;
static int s_values_row;       // what is chosen: ROW_EXERCISE to LONG_REST_EVERY
static int s_values[ARRAY_LENGTH(s_exercise_seconds) + 1];
static int s_values_count;

static bool prv_values_are_percents(void) {
  return s_values_row == ROW_EXERCISE && prv_is_mixed();
}

static int prv_current(int row) {
  const Durations durations = workouts_durations();
  if (row == ROW_REST) {
    return durations.rest;
  }
  if (row == ROW_LONG_REST) {
    // One that isn't longer than the normal rest does nothing.
    return durations.long_rest > durations.rest ? durations.long_rest : 0;
  }
  if (row == LONG_REST_EVERY) {
    return durations.long_rest_every;
  }
  if (prv_is_custom()) {
    return (prv_is_mixed() ? 100 : s_info.each) * s_to / s_from;
  }
  return durations.exercise;
}

static void prv_write(char *text, size_t size, int row, int value) {
  if (row == ROW_EXERCISE && prv_is_mixed()) {
    const int hundredths = value % 100;
    if (value == 100) {
      snprintf(text, size, "x1 (original)");
    } else if (hundredths == 0) {
      snprintf(text, size, "x%d", value / 100);
    } else if (hundredths % 10 == 0) {
      snprintf(text, size, "x%d.%d", value / 100, hundredths / 10);
    } else {
      snprintf(text, size, "x%d.%02d", value / 100, hundredths);
    }
  } else if (row == LONG_REST_EVERY) {
    snprintf(text, size, "Every %d exercises", value);
  } else if (value == 0) {
    snprintf(text, size, "None");
  } else {
    snprintf(text, size, "%d sec", value);
  }
}

// Fills the list, and returns the row of the current value.
static int prv_fill_values(void) {
  const int *values = s_exercise_seconds;
  int count = prv_is_custom() ? (int)ARRAY_LENGTH(s_exercise_seconds) : SETTING_COUNT;
  if (s_values_row == ROW_REST) {
    values = s_rest_seconds;
    count = ARRAY_LENGTH(s_rest_seconds);
  } else if (s_values_row == ROW_LONG_REST) {
    values = s_long_rest_seconds;
    count = ARRAY_LENGTH(s_long_rest_seconds);
  } else if (s_values_row == LONG_REST_EVERY) {
    values = s_every;
    count = ARRAY_LENGTH(s_every);
  } else if (prv_is_mixed()) {
    values = s_percents;
    count = ARRAY_LENGTH(s_percents);
  }
  const int current = prv_current(s_values_row);
  int current_row = -1;
  s_values_count = 0;
  for (int i = 0; i < count; i++) {
    if (s_values_row == ROW_LONG_REST && values[i] > 0 && values[i] <= prv_current(ROW_REST)) {
      continue;
    }
    if (current_row < 0 && current <= values[i]) {
      current_row = s_values_count;
      if (current < values[i]) {
        s_values[s_values_count++] = current;  // one that isn't in the list, such as 35
      }
    }
    s_values[s_values_count++] = values[i];
  }
  if (current_row < 0) {
    current_row = s_values_count;
    s_values[s_values_count++] = current;
  }
  return current_row;
}

static uint16_t prv_values_rows(MenuLayer *menu, uint16_t section, void *context) {
  return s_values_count;
}

static int16_t prv_values_row_height(MenuLayer *menu, MenuIndex *index, void *context) {
  return list_row_height(menu, index, prv_values_are_percents());
}

static const char *prv_name(int row) {
  switch (row) {
    case ROW_REST: return "Rest";
    case ROW_LONG_REST:
    case LONG_REST_EVERY: return "Long rest";
    default: return prv_is_mixed() ? MIXED_NAME : "Exercise";
  }
}

static void prv_values_draw_header(GContext *ctx, const Layer *cell, uint16_t section,
                                   void *context) {
  list_draw_header(ctx, cell, prv_name(s_values_row));
}

static void prv_values_draw_row(GContext *ctx, const Layer *cell, MenuIndex *index,
                                void *context) {
  const int value = s_values[index->row];
  char text[24];
  char total[16];
  prv_write(text, sizeof(text), s_values_row, value);
  snprintf(total, sizeof(total), "Total: %d min", workouts_minutes(&s_info, value, 100));
  menu_cell_basic_draw(ctx, cell, text, prv_values_are_percents() ? total : NULL, NULL);
}

static void prv_values_select(MenuLayer *menu, MenuIndex *index, void *context) {
  const int value = s_values[index->row];
  if (s_values_row == ROW_EXERCISE && prv_is_custom()) {
    prv_stretch(value, prv_is_mixed() ? 100 : s_info.each);
  } else if (value != prv_current(s_values_row)) {
    Durations durations = workouts_durations();
    int *const changed = s_values_row == ROW_REST ? &durations.rest :
                         s_values_row == ROW_LONG_REST ? &durations.long_rest :
                         s_values_row == LONG_REST_EVERY ? &durations.long_rest_every :
                         &durations.exercise;
    *changed = value;
    workouts_set_durations(durations);
    app_send_settings();
    workouts_get_info(s_workout, &s_info);  // it may have more or fewer long rests now
  }
  if (s_values_row == ROW_LONG_REST && value > 0) {
    // The same list goes on with how often.
    s_values_row = LONG_REST_EVERY;
    const int row = prv_fill_values();
    menu_layer_reload_data(menu);
    menu_layer_set_selected_index(menu, MenuIndex(0, row), MenuRowAlignCenter, false);
    return;
  }
  window_stack_pop(true);
}

static void prv_values_load(Window *window) {
  const int row = prv_fill_values();
  list_load(window, &s_values_list, (MenuLayerCallbacks) {
    .get_num_rows = prv_values_rows,
    .get_header_height = list_header_height,
    .get_cell_height = prv_values_row_height,
    .draw_header = prv_values_draw_header,
    .draw_row = prv_values_draw_row,
    .select_click = prv_values_select,
  }, row);
}

static void prv_values_unload(Window *window) {
  list_unload(&s_values_list);
  window_destroy(window);
}

static void prv_values_open(int row) {
  s_values_row = row;
  Window *window = window_create();
  window_set_window_handlers(window, (WindowHandlers) {
    .load = prv_values_load,
    .unload = prv_values_unload,
  });
  window_stack_push(window, true);
}

// ---------------------------------------------------------------------------
// The screen itself
// ---------------------------------------------------------------------------

static bool prv_has_equipment(void) {
  return workouts_possible_equipment(s_workout) != EQUIPMENT_NONE;
}

// Which of the ROW_... a row of the list is.
static int prv_row(const MenuIndex *index) {
  return index->row >= ROW_EQUIPMENT && !prv_has_equipment() ? index->row + 1 : index->row;
}

static uint16_t prv_rows(MenuLayer *menu, uint16_t section, void *context) {
  return (workouts_can_have_long_rests(s_workout) ? ROW_COUNT : ROW_LONG_REST) -
         (prv_has_equipment() ? 0 : 1);
}

static int16_t prv_row_height(MenuLayer *menu, MenuIndex *index, void *context) {
  return list_row_height(menu, index, prv_row(index) != ROW_START);
}

static void prv_draw_header(GContext *ctx, const Layer *cell, uint16_t section, void *context) {
  char text[NAME_BYTES + 10];
  if (prv_is_custom()) {
    snprintf(text, sizeof(text), "%s, %d min", s_info.name, workouts_minutes(&s_info, s_to, s_from));
  } else {
    snprintf(text, sizeof(text), "%s", s_info.name);
  }
  list_draw_header(ctx, cell, text);
}

static void prv_draw_row(GContext *ctx, const Layer *cell, MenuIndex *index, void *context) {
  const int row = prv_row(index);
  char text[40];
  if (row == ROW_START) {
    // On round screens, the other rows show their second line only when they are selected.
    char exercise[16];
    char both[64];
    prv_write(exercise, sizeof(exercise), ROW_EXERCISE, prv_current(ROW_EXERCISE));
    prv_write(text, sizeof(text), ROW_REST, prv_current(ROW_REST));
    if (prv_current(ROW_REST) > 0) {
      snprintf(both, sizeof(both), "%s, rest %s", exercise, text);
    } else {
      snprintf(both, sizeof(both), "%s, no rest", exercise);
    }
    menu_cell_basic_draw(ctx, cell, "Start", PBL_IF_ROUND_ELSE(both, NULL), NULL);
    return;
  }
  if (row == ROW_EQUIPMENT) {
    equipment_screen_write(text, sizeof(text));
    menu_cell_basic_draw(ctx, cell, "Equipment", text, NULL);
    return;
  }
  const int value = prv_current(row);
  if (row == ROW_LONG_REST && value > 0) {
    snprintf(text, sizeof(text), LONG_REST_TEXT, value, prv_current(LONG_REST_EVERY));
  } else {
    prv_write(text, sizeof(text), row, value);
  }
  menu_cell_basic_draw(ctx, cell, prv_name(row), text, NULL);
}

static void prv_select(MenuLayer *menu, MenuIndex *index, void *context) {
  const int row = prv_row(index);
  if (row == ROW_START) {
    workout_screen_open(s_workout);
  } else if (row == ROW_EQUIPMENT) {
    equipment_screen_open();
  } else {
    prv_values_open(row);
  }
}

static void prv_load(Window *window) {
  list_load(window, &s_list, (MenuLayerCallbacks) {
    .get_num_rows = prv_rows,
    .get_header_height = list_header_height,
    .get_cell_height = prv_row_height,
    .draw_header = prv_draw_header,
    .draw_row = prv_draw_row,
    .select_click = prv_select,
  }, ROW_START);
}

static void prv_unload(Window *window) {
  list_unload(&s_list);
  window_destroy(window);
  s_window = NULL;
}

void start_screen_open(int workout) {
  s_workout = workout;
  workouts_get_info(workout, &s_info);
  prv_stretch(1, 1);
  s_window = window_create();
  window_set_window_handlers(s_window, (WindowHandlers) {
    .load = prv_load,
    .unload = prv_unload,
  });
  window_stack_push(s_window, true);
}

void start_screen_refresh(void) {
  if (!s_window) {
    return;
  }
  const WorkoutInfo before = s_info;
  workouts_get_info(s_workout, &s_info);
  if (before.count > 0 && s_info.count == 0) {
    s_info = before;
    window_stack_remove(s_window, false);  // the workout was deleted on the phone
    return;
  }
  if (s_info.seconds != before.seconds || s_info.each != before.each) {
    prv_stretch(1, 1);  // it was changed on the phone
  }
  menu_layer_reload_data(s_list.menu);
}
