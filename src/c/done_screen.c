// "Done": Pebble's smiling star on green, as on the watch's own confirmations. Unlike
// those, it stays until a button is pressed: after a plank, nobody looks at once.

#include "done_screen.h"

#include <pebble.h>

#include "workouts.h"

#define LARGE PBL_IF_RECT_ELSE(PBL_DISPLAY_WIDTH >= 200, PBL_DISPLAY_WIDTH >= 260)
#define STAR_SIZE 80
#define STAR_TOP PBL_IF_RECT_ELSE(LARGE ? 36 : 12, LARGE ? 44 : 18)
#define TITLE_FONT (LARGE ? FONT_KEY_GOTHIC_28_BOLD : FONT_KEY_GOTHIC_24_BOLD)
#define TITLE_HEIGHT (LARGE ? 32 : 26)
#define DETAIL_FONT (LARGE ? FONT_KEY_GOTHIC_24 : FONT_KEY_GOTHIC_18)
#define DETAIL_HEIGHT (LARGE ? 28 : 22)

static Window *s_window;
static Layer *s_layer;
static GDrawCommandSequence *s_star;
static Animation *s_animation;
static uint32_t s_elapsed;
static WorkoutInfo s_info;

static void prv_draw(Layer *layer, GContext *ctx) {
  const GRect bounds = layer_get_bounds(layer);
  GDrawCommandFrame *frame = gdraw_command_sequence_get_frame_by_elapsed(s_star, s_elapsed);
  if (frame) {
    gdraw_command_frame_draw(ctx, s_star, frame,
                             GPoint((bounds.size.w - STAR_SIZE) / 2, STAR_TOP));
  }
  const int title_top = STAR_TOP + STAR_SIZE + 8;
  graphics_context_set_text_color(ctx, GColorBlack);
  graphics_draw_text(ctx, "Done", fonts_get_system_font(TITLE_FONT),
                     GRect(0, title_top, bounds.size.w, TITLE_HEIGHT),
                     GTextOverflowModeWordWrap, GTextAlignmentCenter, NULL);
  char detail[2 * NAME_BYTES];
  snprintf(detail, sizeof(detail), "%s, %d min", s_info.name, s_info.minutes);
  const int margin = PBL_IF_RECT_ELSE(4, LARGE ? 40 : 28);
  graphics_draw_text(ctx, detail, fonts_get_system_font(DETAIL_FONT),
                     GRect(margin, title_top + TITLE_HEIGHT, bounds.size.w - 2 * margin,
                           DETAIL_HEIGHT),
                     GTextOverflowModeTrailingEllipsis, GTextAlignmentCenter, NULL);
}

static void prv_update(Animation *animation, const AnimationProgress progress) {
  const uint32_t last = gdraw_command_sequence_get_total_duration(s_star) - 1;
  s_elapsed = (uint32_t)((uint64_t)progress * last / ANIMATION_NORMALIZED_MAX);
  layer_mark_dirty(s_layer);
}

static const AnimationImplementation s_implementation = { .update = prv_update };

static void prv_stopped(Animation *animation, bool finished, void *context) {
  s_animation = NULL;
}

static void prv_close_click(ClickRecognizerRef recognizer, void *context) {
  window_stack_pop(true);
}

static void prv_clicks(void *context) {
  window_single_click_subscribe(BUTTON_ID_UP, prv_close_click);
  window_single_click_subscribe(BUTTON_ID_SELECT, prv_close_click);
  window_single_click_subscribe(BUTTON_ID_DOWN, prv_close_click);
}

static void prv_load(Window *window) {
  Layer *root = window_get_root_layer(window);
  s_star = gdraw_command_sequence_create_with_resource(RESOURCE_ID_CONFIRM_SEQUENCE);
  s_layer = layer_create(layer_get_bounds(root));
  layer_set_update_proc(s_layer, prv_draw);
  layer_add_child(root, s_layer);

  s_elapsed = 0;
  s_animation = animation_create();
  animation_set_implementation(s_animation, &s_implementation);
  animation_set_curve(s_animation, AnimationCurveLinear);
  animation_set_duration(s_animation, gdraw_command_sequence_get_total_duration(s_star));
  animation_set_handlers(s_animation, (AnimationHandlers) { .stopped = prv_stopped }, NULL);
  animation_schedule(s_animation);
}

static void prv_unload(Window *window) {
  if (s_animation) {
    animation_unschedule(s_animation);
  }
  layer_destroy(s_layer);
  gdraw_command_sequence_destroy(s_star);
  window_destroy(window);
  s_window = NULL;
}

void done_screen_open(int workout) {
  workouts_get_info(workout, &s_info);
  s_window = window_create();
  window_set_background_color(s_window, PBL_IF_COLOR_ELSE(GColorScreaminGreen, GColorWhite));
  window_set_click_config_provider(s_window, prv_clicks);
  window_set_window_handlers(s_window, (WindowHandlers) {
    .load = prv_load,
    .unload = prv_unload,
  });
  window_stack_push(s_window, true);
}
