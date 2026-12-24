// 7 Min Workout: a circuit of exercises with a moving figure and a large name for each.
//
// This file has the list of workouts under a clock strip, and the messages from the phone.
// workouts.c knows the workouts, workout_screen.c runs one, figure.c draws the figures, and
// done_screen.c ends it.
//
// Inspired by 7-Minute+ by Ycleptic Studios.

#include <pebble.h>

#include "workout_screen.h"
#include "workouts.h"

// The settings from the phone: all workouts in one message (MAX_CUSTOM_BYTES in workouts.c)
// and two numbers.
#define INBOX_SIZE 3200
#define OUTBOX_SIZE 16

// ---------------------------------------------------------------------------
// Layout
// ---------------------------------------------------------------------------

// The strip at the top, with the time and the date in black on white, as in 3 Tasks and
// Notes++. In both fonts, digits and capitals are 14 pixels tall and start 10 pixels below
// the top of their text box. Round screens show the time alone, smaller: its digits are 11
// pixels tall and start 7 pixels down.
#define STRIP_HEIGHT PBL_IF_ROUND_ELSE(26, 28)
#define STRIP_TIME_FONT PBL_IF_ROUND_ELSE(FONT_KEY_GOTHIC_18_BOLD, FONT_KEY_GOTHIC_24_BOLD)
#define STRIP_TEXT_BOX_HEIGHT 30
#define STRIP_DIGIT_HEIGHT PBL_IF_ROUND_ELSE(11, 14)
#define STRIP_DIGIT_TOP PBL_IF_ROUND_ELSE(7, 10)
#define TIME_DATE_GAP 6        // space between the time and the date's slash
#define TEXT_LEFT (PBL_DISPLAY_WIDTH >= 200 ? 10 : 5)  // level with the names in the list

static Window *s_window;
static Layer *s_strip;
static MenuLayer *s_menu;

// ---------------------------------------------------------------------------
// The clock strip
// ---------------------------------------------------------------------------

// Draws the time in bold and the date ("/ TUE 15") in the regular weight,
// in black on white, above a 1-pixel black line. Both stand on the same
// baseline. Round screens show only the time, centred: near the top of a
// round screen there is no room for both, and lower down the strip would
// take too much of the screen.
static void prv_draw_strip(Layer *layer, GContext *ctx) {
  const GRect bounds = layer_get_bounds(layer);
  graphics_context_set_fill_color(ctx, GColorWhite);
  graphics_fill_rect(ctx, bounds, 0, GCornerNone);

  char time_text[12];
  clock_copy_time_string(time_text, sizeof(time_text));

  const time_t now = time(NULL);
  const struct tm *today = localtime(&now);
  char weekday[12];
  strftime(weekday, sizeof(weekday), "%a", today);
  for (char *c = weekday; *c != '\0'; c++) {
    if (*c >= 'a' && *c <= 'z') {
      *c = *c - 'a' + 'A';
    }
  }
  char date_text[20];
  snprintf(date_text, sizeof(date_text), "/ %s %d", weekday, today->tm_mday);

  const GFont time_font = fonts_get_system_font(STRIP_TIME_FONT);
  const GFont date_font = fonts_get_system_font(FONT_KEY_GOTHIC_24);
  const GRect measure = GRect(0, 0, bounds.size.w, STRIP_TEXT_BOX_HEIGHT);
  const int time_width = graphics_text_layout_get_content_size(
      time_text, time_font, measure, GTextOverflowModeTrailingEllipsis,
      GTextAlignmentLeft).w;
  const int date_width = graphics_text_layout_get_content_size(
      date_text, date_font, measure, GTextOverflowModeTrailingEllipsis,
      GTextAlignmentLeft).w;

#if defined(PBL_ROUND)
  const int x = (bounds.size.w - time_width) / 2;
#else
  const int x = TEXT_LEFT;
#endif
  // Digits vertically centred in the strip (on round screens, in its lower
  // part, where the screen is wide enough for them).
  const int digits_top = PBL_IF_ROUND_ELSE(bounds.size.h - 7 - STRIP_DIGIT_HEIGHT,
                                           (bounds.size.h - STRIP_DIGIT_HEIGHT) / 2);
  const int y = digits_top - STRIP_DIGIT_TOP;

  graphics_context_set_text_color(ctx, GColorBlack);
  graphics_draw_text(ctx, time_text, time_font,
                     GRect(x, y, time_width + 4, STRIP_TEXT_BOX_HEIGHT),
                     GTextOverflowModeTrailingEllipsis, GTextAlignmentLeft, NULL);
  // The date only where it fits, and not on round screens.
  if (!PBL_IF_ROUND_ELSE(true, false) && x + time_width + TIME_DATE_GAP + date_width <= bounds.size.w) {
    graphics_draw_text(ctx, date_text, date_font,
                       GRect(x + time_width + TIME_DATE_GAP, y, date_width + 4,
                             STRIP_TEXT_BOX_HEIGHT),
                       GTextOverflowModeTrailingEllipsis, GTextAlignmentLeft, NULL);
  }

  // A thin line along the bottom, so the strip stands apart from what is
  // under it.
  graphics_context_set_fill_color(ctx, GColorBlack);
  graphics_fill_rect(ctx, GRect(0, bounds.size.h - 1, bounds.size.w, 1), 0, GCornerNone);
}

static void prv_minute_tick(struct tm *tick_time, TimeUnits units_changed) {
  if (s_strip) {
    layer_mark_dirty(s_strip);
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

  s_strip = layer_create(GRect(0, 0, bounds.size.w, STRIP_HEIGHT));
  layer_set_update_proc(s_strip, prv_draw_strip);
  layer_add_child(root, s_strip);

  s_menu = menu_layer_create(GRect(0, STRIP_HEIGHT, bounds.size.w, bounds.size.h - STRIP_HEIGHT));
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
