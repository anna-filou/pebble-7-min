#include "app.h"

#include <pebble.h>

#include "workout_screen.h"
#include "workouts.h"

// The settings from the phone: all workouts in one message (MAX_CUSTOM_BYTES in workouts.c)
// and eleven numbers.
#define INBOX_SIZE 3200
#define OUTBOX_SIZE 80  // five numbers

static void (*s_changed)(void);

// Draws the screen that is open again, with the new time.
static void prv_minute_tick(struct tm *tick_time, TimeUnits units_changed) {
  Window *window = window_stack_get_top_window();
  if (window) {
    layer_mark_dirty(window_get_root_layer(window));
  }
}

#if ALL_WORKOUTS
// If it doesn't arrive, the next message from the phone starts it again. The phone sends one
// whenever the app opens.
void app_send_settings(void) {
  DictionaryIterator *message;
  if (app_message_outbox_begin(&message) != APP_MSG_OK) {
    return;
  }
  const Durations durations = workouts_durations();
  dict_write_int32(message, MESSAGE_KEY_DURATION, durations.exercise);
  dict_write_int32(message, MESSAGE_KEY_REST, durations.rest);
  dict_write_int32(message, MESSAGE_KEY_LONG_REST, durations.long_rest);
  dict_write_int32(message, MESSAGE_KEY_LONG_REST_EVERY, durations.long_rest_every);
  dict_write_int32(message, MESSAGE_KEY_EQUIPMENT, workouts_equipment());
  app_message_outbox_send();
}
#endif

static void prv_inbox_received(DictionaryIterator *message, void *context) {
  const bool changed = workouts_receive(message);
#if ALL_WORKOUTS
  if (workouts_unsent()) {
    app_send_settings();
  }
#endif
  if (!changed) {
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
