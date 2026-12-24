#include "app.h"

#include <pebble.h>

#include "workout_screen.h"
#include "workouts.h"

// The settings from the phone: all workouts in one message (MAX_CUSTOM_BYTES in workouts.c)
// and seven numbers.
#define INBOX_SIZE 3200
#define OUTBOX_SIZE 16

static void (*s_changed)(void);

// Draws the screen that is open again, with the new time.
static void prv_minute_tick(struct tm *tick_time, TimeUnits units_changed) {
  Window *window = window_stack_get_top_window();
  if (window) {
    layer_mark_dirty(window_get_root_layer(window));
  }
}

static void prv_inbox_received(DictionaryIterator *message, void *context) {
  if (!workouts_receive(message)) {
    return;
  }
  workout_screen_refresh();
  if (s_changed) {
    s_changed();
  }
}

static void prv_inbox_dropped(AppMessageResult reason, void *context) {
  APP_LOG(APP_LOG_LEVEL_WARNING, "Message from the phone dropped: %d", (int)reason);
}

void app_start(void (*changed)(void)) {
  s_changed = changed;
  workouts_init();

  app_message_register_inbox_received(prv_inbox_received);
  app_message_register_inbox_dropped(prv_inbox_dropped);
  app_message_open(INBOX_SIZE, OUTBOX_SIZE);

  tick_timer_service_subscribe(MINUTE_UNIT, prv_minute_tick);
}

void app_stop(void) {
  tick_timer_service_unsubscribe();
  workouts_deinit();
}
