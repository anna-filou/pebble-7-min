// The workout itself.
//
// Each exercise has two parts: a rest, which shows what comes next ("Get ready for"), and
// the work. Both look the same: the name, the moving figure, the seconds in the corner, and
// a thick coloured frame along the edge of the screen (a ring on round screens). The frame
// starts full and empties counterclockwise from 12 o'clock: orange for work, blue for rest.
//
// UP and DOWN go one part back or ahead: from an exercise to the rest before the next one,
// then to that exercise, and so on. SELECT pauses, and an action bar then shows what the
// buttons do. BACK pauses first, so one wrong press doesn't end a workout; while paused, it
// leaves.
//
// One Animation as long as the part keeps the time, and its end starts the next part.

#include "workout_screen.h"

#include <pebble.h>

#include "done_screen.h"
#include "figure.h"
#include "workouts.h"

// ---------------------------------------------------------------------------
// Layout
// ---------------------------------------------------------------------------

// Pebble Time 2 and Pebble Round 2 have larger screens than the others.
#define LARGE PBL_IF_RECT_ELSE(PBL_DISPLAY_WIDTH >= 200, PBL_DISPLAY_WIDTH >= 260)

#define FRAME (LARGE ? 22 : 14)          // thickness of the coloured frame
#define SIDE_SPACE 3                     // between the frame and anything inside it

// Names use the first font if they need no more than two lines in it (one on Pebble Time
// Round, or no room is left for the figure), and otherwise the second.
#define NAME_FONT (LARGE ? FONT_KEY_GOTHIC_28_BOLD : FONT_KEY_GOTHIC_24_BOLD)
#define SMALL_NAME_FONT (LARGE ? FONT_KEY_GOTHIC_24_BOLD : FONT_KEY_GOTHIC_18_BOLD)
#define NAME_MOST_HEIGHT PBL_IF_RECT_ELSE(LARGE ? 60 : 52, LARGE ? 60 : 30)
#define READY_FONT (LARGE ? FONT_KEY_GOTHIC_24 : FONT_KEY_GOTHIC_18)
#define READY_TEXT "Get ready for"
#define READY_HEIGHT (LARGE ? 25 : 18)
// Where the text starts, down from the frame. The fonts leave empty space above the letters.
#define TEXT_TOP PBL_IF_RECT_ELSE(LARGE ? -3 : -4, LARGE ? 10 : 7)
#define NAME_EXTRA_TOP PBL_IF_RECT_ELSE(LARGE ? 8 : 3, 0)  // when the name is alone
#define FIGURE_SPACE (LARGE ? 8 : 5)                   // between the name and the figure

#define SECONDS_FONT (LARGE ? FONT_KEY_LECO_26_BOLD_NUMBERS_AM_PM : FONT_KEY_LECO_20_BOLD_NUMBERS)
#define SECONDS_HEIGHT (LARGE ? 26 : 20)
#define SECONDS_SPACE (LARGE ? 5 : 4)    // between the seconds and the frame

// On black and white screens, work is black and rest is grey (a pattern of dots).
#define WORK_COLOR PBL_IF_COLOR_ELSE(GColorOrange, GColorBlack)
#define REST_COLOR PBL_IF_COLOR_ELSE(GColorBlueMoon, GColorLightGray)

#define REDRAW_MS 62                     // 16 times a second, as the figures

// ---------------------------------------------------------------------------
// State
// ---------------------------------------------------------------------------

static Window *s_window;
static Layer *s_layer;
static ActionBarLayer *s_action_bar;
static GBitmap *s_icon_previous;
static GBitmap *s_icon_resume;
static GBitmap *s_icon_next;

static int s_workout;
static Exercise s_exercises[MAX_EXERCISES];
static int s_count;

static int s_index;            // the exercise now, or the next one during a rest
static bool s_resting;
static bool s_paused;
static uint32_t s_duration;    // of this part, in milliseconds
static uint32_t s_elapsed;
static uint32_t s_start;       // s_elapsed when the animation started (after a pause, not 0)
static Animation *s_animation;

static Figure *s_figure;
static GDrawCommandFrame *s_frame;  // the figure's frame on the screen
static int s_name_top;         // set by prv_layout
static int s_name_height;
static const char *s_name_font;
static int s_seconds_shown;
#if defined(PBL_RECT)
static int s_seconds_width;    // of the widest number, set by prv_layout
#endif

// ---------------------------------------------------------------------------
// The layout: where the name and the figure go
// ---------------------------------------------------------------------------

// Beside the action bar, everything moves into the width that is left. Round screens keep
// the ring where it is, under the bar, and only leave the same space free on both sides.
static int prv_width(void) {
  return PBL_DISPLAY_WIDTH - PBL_IF_RECT_ELSE(s_paused ? ACTION_BAR_WIDTH : 0, 0);
}

static int prv_side_space(void) {
  return PBL_IF_ROUND_ELSE(s_paused ? ACTION_BAR_WIDTH : FRAME, FRAME) + SIDE_SPACE;
}

static GRect prv_text_box(int top, int height) {
  const int space = prv_side_space();
  return GRect(space, top, prv_width() - 2 * space, height);
}

// On round screens, text keeps clear of the ring by itself.
static GTextAttributes *prv_text_attributes(void) {
  GTextAttributes *attributes = graphics_text_attributes_create();
#if defined(PBL_ROUND)
  graphics_text_attributes_enable_screen_text_flow(attributes, FRAME + SIDE_SPACE);
#endif
  return attributes;
}

#if defined(PBL_RECT)
static int prv_measure_seconds(void) {
  return graphics_text_layout_get_content_size(
      s_duration >= 100000 ? "000" : "00", fonts_get_system_font(SECONDS_FONT),
      GRect(0, 0, PBL_DISPLAY_WIDTH, 60), GTextOverflowModeWordWrap, GTextAlignmentRight).w;
}
#endif

// The top of the seconds' digits, with a little space above them.
static int prv_seconds_top(void) {
  return PBL_DISPLAY_HEIGHT - FRAME - SECONDS_SPACE - SECONDS_HEIGHT - PBL_IF_RECT_ELSE(0, 2);
}

#if defined(PBL_ROUND)
static int prv_square_root(int n) {
  int root = 0;
  while ((root + 1) * (root + 1) <= n) {
    root++;
  }
  return root;
}
#endif

// Where the figure may be in row y: inside the frame and clear of the seconds.
static bool prv_figure_room(int y, int *left, int *right) {
#if defined(PBL_RECT)
  *left = FRAME + SIDE_SPACE;
  *right = prv_width() - FRAME - SIDE_SPACE;
  if (y >= prv_seconds_top()) {
    *right = prv_width() - FRAME - SECONDS_SPACE - s_seconds_width - 4;
  }
  return y < PBL_DISPLAY_HEIGHT - FRAME;
#else
  const int radius = PBL_DISPLAY_WIDTH / 2 - FRAME - SIDE_SPACE;
  const int away = y - PBL_DISPLAY_HEIGHT / 2;
  if (away <= -radius || away >= radius || y >= prv_seconds_top()) {
    return false;
  }
  const int half = prv_square_root(radius * radius - away * away);
  const int most = PBL_DISPLAY_WIDTH / 2 - prv_side_space();
  *left = PBL_DISPLAY_WIDTH / 2 - (half < most ? half : most);
  *right = PBL_DISPLAY_WIDTH / 2 + (half < most ? half : most);
  return true;
#endif
}

static int prv_measure_name(const char *font, int top) {
  GTextAttributes *attributes = prv_text_attributes();
  const int height = graphics_text_layout_get_content_size_with_attributes(
      s_exercises[s_index].name, fonts_get_system_font(font),
      prv_text_box(top, PBL_DISPLAY_HEIGHT), GTextOverflowModeWordWrap, GTextAlignmentCenter,
      attributes).h;
  graphics_text_attributes_destroy(attributes);
  return height;
}

// Works out the layout for this part, and loads the figure in the size that fits. Called
// whenever the name, the part or the width changes.
static void prv_layout(void) {
  const Exercise *exercise = &s_exercises[s_index];
  figure_destroy(s_figure);
  s_figure = NULL;
  s_frame = NULL;

  s_name_top = FRAME + TEXT_TOP + (s_resting ? READY_HEIGHT : NAME_EXTRA_TOP);
  s_name_font = NAME_FONT;
  s_name_height = prv_measure_name(s_name_font, s_name_top);
  if (s_name_height > NAME_MOST_HEIGHT && exercise->figure) {
    s_name_font = SMALL_NAME_FONT;
    s_name_height = prv_measure_name(s_name_font, s_name_top);
  }
#if defined(PBL_RECT)
  s_seconds_width = prv_measure_seconds();
#endif
  if (exercise->figure) {
    s_figure = figure_create(exercise->figure, exercise->mirror,
                             s_name_top + s_name_height + FIGURE_SPACE,
                             PBL_DISPLAY_HEIGHT - FRAME - 2, prv_figure_room);
  }
  layer_mark_dirty(s_layer);
}

// ---------------------------------------------------------------------------
// Drawing
// ---------------------------------------------------------------------------

// What is left of the frame. "left" goes down from "whole" to 0.
static void prv_draw_frame(GContext *ctx, uint32_t left, uint32_t whole) {
  graphics_context_set_fill_color(ctx, s_resting ? REST_COLOR : WORK_COLOR);
#if defined(PBL_ROUND)
  graphics_fill_radial(ctx, GRect(0, 0, PBL_DISPLAY_WIDTH, PBL_DISPLAY_HEIGHT),
                       GOvalScaleModeFitCircle, FRAME, 0,
                       (int32_t)((uint64_t)TRIG_MAX_ANGLE * left / whole));
#else
  // Five straight pieces, clockwise from 12 o'clock. Each owns one corner, so the moving
  // end is always a straight cut.
  const int w = prv_width();
  const int h = PBL_DISPLAY_HEIGHT;
  const int lengths[] = { w - w / 2, h - FRAME, w - FRAME, h - FRAME, w / 2 - FRAME };
  int length = (int)((uint64_t)(2 * w + 2 * h - 4 * FRAME) * left / whole);
  for (int i = 0; i < 5 && length > 0; i++) {
    const int part = length < lengths[i] ? length : lengths[i];
    const GRect pieces[] = {
      GRect(w / 2, 0, part, FRAME),
      GRect(w - FRAME, FRAME, FRAME, part),
      GRect(w - FRAME - part, h - FRAME, part, FRAME),
      GRect(0, h - FRAME - part, FRAME, part),
      GRect(FRAME, 0, part, FRAME),
    };
    graphics_fill_rect(ctx, pieces[i], 0, GCornerNone);
    length -= part;
  }
#endif
}

static void prv_draw_text(GContext *ctx, const char *text, const char *font, int top, int height) {
  GTextAttributes *attributes = prv_text_attributes();
  graphics_draw_text(ctx, text, fonts_get_system_font(font), prv_text_box(top, height),
                     GTextOverflowModeWordWrap, GTextAlignmentCenter, attributes);
  graphics_text_attributes_destroy(attributes);
}

static int prv_seconds_left(void) {
  return (s_duration - s_elapsed + 999) / 1000;
}

static void prv_draw(Layer *layer, GContext *ctx) {
  graphics_context_set_fill_color(ctx, GColorWhite);
  graphics_fill_rect(ctx, layer_get_bounds(layer), 0, GCornerNone);
  prv_draw_frame(ctx, s_duration - s_elapsed, s_duration);

  graphics_context_set_text_color(ctx, GColorBlack);
  if (s_resting) {
    graphics_draw_text(ctx, READY_TEXT, fonts_get_system_font(READY_FONT),
                       prv_text_box(FRAME + TEXT_TOP, READY_HEIGHT + 8),
                       GTextOverflowModeWordWrap, GTextAlignmentCenter, NULL);
  }
  int name_top = s_name_top;
  if (!s_exercises[s_index].figure) {
    // Without a figure, the name stands in the middle.
    const int space = prv_seconds_top() - name_top - s_name_height;
    name_top += space > 0 ? space / 2 : 0;
  }
  prv_draw_text(ctx, s_exercises[s_index].name, s_name_font, name_top, s_name_height + 8);

  if (s_figure && s_frame) {
    figure_draw(ctx, s_figure, s_frame);
  }

  char seconds[8];
  snprintf(seconds, sizeof(seconds), "%d", prv_seconds_left());
  const int font_top = LARGE ? 5 : 4;  // empty space above the digits in the font
  const GRect box = GRect(0, prv_seconds_top() - font_top,
                          prv_width() - PBL_IF_RECT_ELSE(FRAME + SECONDS_SPACE, 0),
                          SECONDS_HEIGHT + 12);
  graphics_draw_text(ctx, seconds, fonts_get_system_font(SECONDS_FONT), box,
                     GTextOverflowModeWordWrap,
                     PBL_IF_RECT_ELSE(GTextAlignmentRight, GTextAlignmentCenter), NULL);
}

// ---------------------------------------------------------------------------
// Time
// ---------------------------------------------------------------------------

static void prv_begin(int index, bool resting);
static void prv_step(bool ahead);

static void prv_update(Animation *animation, const AnimationProgress progress) {
  const uint32_t before = s_elapsed;
  s_elapsed = s_start + (uint32_t)((uint64_t)(s_duration - s_start) * progress /
                                   ANIMATION_NORMALIZED_MAX);
  if (s_elapsed / REDRAW_MS == before / REDRAW_MS && s_seconds_shown == prv_seconds_left()) {
    return;
  }
  s_seconds_shown = prv_seconds_left();
  if (s_figure) {
    s_frame = figure_frame_at(s_figure, s_elapsed);
  }
  layer_mark_dirty(s_layer);
}

static const AnimationImplementation s_implementation = { .update = prv_update };

static void prv_stopped(Animation *animation, bool finished, void *context) {
  s_animation = NULL;
  if (!finished) {
    return;  // paused, or the screen was closed
  }
  const bool work_next = s_resting;
  prv_step(true);
  // As a flick of the wrist would: only for a moment, and only if the watch's own backlight
  // settings allow it (with the ambient light sensor on, only in the dark).
  light_enable_interaction();
  if (work_next) {
    vibes_double_pulse();
  } else {
    vibes_long_pulse();
  }
}

static void prv_run(void) {
  s_start = s_elapsed;
  s_animation = animation_create();
  animation_set_implementation(s_animation, &s_implementation);
  animation_set_curve(s_animation, AnimationCurveLinear);
  animation_set_duration(s_animation, s_duration - s_elapsed);
  animation_set_handlers(s_animation, (AnimationHandlers) { .stopped = prv_stopped }, NULL);
  animation_schedule(s_animation);
}

// The rest before an exercise; before the first, it is the time to get ready.
static int prv_rest_before(int index) {
  return index == 0 ? workouts_ready_seconds() : workouts_rest_seconds();
}

// Starts the rest before an exercise, or its work. While paused, it only shows it.
static void prv_begin(int index, bool resting) {
  const int rest = prv_rest_before(index);
  if (s_animation) {
    animation_unschedule(s_animation);
  }
  s_index = index;
  s_resting = resting && rest > 0;
  s_duration = 1000 * (s_resting ? rest : s_exercises[index].seconds);
  s_elapsed = 0;
  s_seconds_shown = prv_seconds_left();
  prv_layout();
  if (s_figure) {
    s_frame = figure_frame_at(s_figure, 0);
  }
  if (!s_paused) {
    prv_run();
  }
}

// Goes to the next part or the one before. After the last one, the workout is done; before
// the first one, it starts again.
static void prv_step(bool ahead) {
  if (ahead && s_resting) {
    prv_begin(s_index, false);
  } else if (ahead && s_index + 1 < s_count) {
    prv_begin(s_index + 1, true);
  } else if (ahead) {
    done_screen_open(s_workout);
    window_stack_remove(s_window, false);
  } else if (!s_resting && prv_rest_before(s_index) > 0) {
    prv_begin(s_index, true);
  } else if (s_index > 0) {
    prv_begin(s_index - 1, false);
  } else {
    prv_begin(0, true);
  }
}

// ---------------------------------------------------------------------------
// Buttons
// ---------------------------------------------------------------------------

static void prv_running_clicks(void *context);
static void prv_paused_clicks(void *context);

static void prv_remove_action_bar(void) {
  if (s_action_bar) {
    action_bar_layer_remove_from_window(s_action_bar);
    action_bar_layer_destroy(s_action_bar);
    s_action_bar = NULL;
  }
}

static void prv_set_paused(bool paused) {
  s_paused = paused;
  if (paused) {
    if (s_animation) {
      animation_unschedule(s_animation);
    }
    // A new one each time: a bar that is taken away while its button is down keeps that
    // icon in its pressed place.
    s_action_bar = action_bar_layer_create();
    action_bar_layer_set_icon(s_action_bar, BUTTON_ID_UP, s_icon_previous);
    action_bar_layer_set_icon(s_action_bar, BUTTON_ID_SELECT, s_icon_resume);
    action_bar_layer_set_icon(s_action_bar, BUTTON_ID_DOWN, s_icon_next);
    action_bar_layer_add_to_window(s_action_bar, s_window);
    action_bar_layer_set_click_config_provider(s_action_bar, prv_paused_clicks);
  } else {
    prv_remove_action_bar();
    window_set_click_config_provider(s_window, prv_running_clicks);
  }
  prv_layout();  // the action bar takes a part of the width
  if (s_figure) {
    s_frame = figure_frame_at(s_figure, s_elapsed);
  }
  if (!paused) {
    prv_run();
  }
}

static void prv_pause_click(ClickRecognizerRef recognizer, void *context) {
  prv_set_paused(true);
}

static void prv_resume_click(ClickRecognizerRef recognizer, void *context) {
  prv_set_paused(false);
}

static void prv_previous_click(ClickRecognizerRef recognizer, void *context) {
  prv_step(false);
}

static void prv_next_click(ClickRecognizerRef recognizer, void *context) {
  prv_step(true);
}

static void prv_leave_click(ClickRecognizerRef recognizer, void *context) {
  window_stack_pop(true);
}

static void prv_running_clicks(void *context) {
  window_single_click_subscribe(BUTTON_ID_UP, prv_previous_click);
  window_single_click_subscribe(BUTTON_ID_DOWN, prv_next_click);
  window_single_click_subscribe(BUTTON_ID_SELECT, prv_pause_click);
  window_single_click_subscribe(BUTTON_ID_BACK, prv_pause_click);
}

static void prv_paused_clicks(void *context) {
  window_single_click_subscribe(BUTTON_ID_UP, prv_previous_click);
  window_single_click_subscribe(BUTTON_ID_SELECT, prv_resume_click);
  window_single_click_subscribe(BUTTON_ID_DOWN, prv_next_click);
  window_single_click_subscribe(BUTTON_ID_BACK, prv_leave_click);
}

// ---------------------------------------------------------------------------
// The window
// ---------------------------------------------------------------------------

static void prv_load(Window *window) {
  Layer *root = window_get_root_layer(window);
  s_layer = layer_create(layer_get_bounds(root));
  layer_set_update_proc(s_layer, prv_draw);
  layer_add_child(root, s_layer);

  s_icon_previous = gbitmap_create_with_resource(RESOURCE_ID_ICON_PREVIOUS);
  s_icon_resume = gbitmap_create_with_resource(RESOURCE_ID_ICON_RESUME);
  s_icon_next = gbitmap_create_with_resource(RESOURCE_ID_ICON_NEXT);
  window_set_click_config_provider(window, prv_running_clicks);

  s_paused = false;
  s_count = workouts_get_exercises(s_workout, s_exercises);
  prv_begin(0, true);
}

static void prv_unload(Window *window) {
  if (s_animation) {
    animation_unschedule(s_animation);
  }
  prv_remove_action_bar();
  gbitmap_destroy(s_icon_previous);
  gbitmap_destroy(s_icon_resume);
  gbitmap_destroy(s_icon_next);
  figure_destroy(s_figure);
  s_figure = NULL;
  s_frame = NULL;
  layer_destroy(s_layer);
  window_destroy(window);
  s_window = NULL;
}

void workout_screen_open(int workout) {
  s_workout = workout;
  s_window = window_create();
  window_set_window_handlers(s_window, (WindowHandlers) {
    .load = prv_load,
    .unload = prv_unload,
  });
  window_stack_push(s_window, true);
}
