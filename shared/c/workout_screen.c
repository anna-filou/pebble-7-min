// The workout itself.
//
// Each exercise but the first has two parts: a rest, which shows what comes next ("NEXT"),
// and the work. Both look the same: the name, the moving figure, the time left in the whole
// workout, and a thick frame along the edge of the screen (a ring on round screens) for the
// time left in this part. The frame starts full and empties counterclockwise from 12 o'clock.
// Work is black on white, and rest is white on black.
//
// The phone sets the rest:
// - A bar along the bottom instead of the frame. During an exercise it gets shorter from left to
//   right, and during a rest it grows from left to right.
// - The strip at the top, with the clock and the time left in minutes and seconds (on round
//   screens, the time left is at the bottom): always, only while paused, or never. Without it,
//   only the minutes left are shown, in the corner.
// - A thin bar for the whole workout, which fills from left to right. It is under the clock, or
//   at the top without one. On round screens with the ring, it is a thin second ring instead,
//   filling clockwise.
// - The colour of the frame or bar during an exercise. The thin bar is one shade lighter, since
//   the exercise matters most.
// - The seconds left in this part in the corner, instead of the minutes left in all. With the
//   strip on rectangular screens, both are shown.
//
// A workout opens paused at its first exercise, with the figure moving, so there is time to
// look, and the action bar shows what the buttons do: UP and DOWN go one part back or ahead,
// and SELECT resumes. While it runs, there is no action bar, but UP and DOWN do the same.
// SELECT pauses, and so does BACK, so one wrong press doesn't end a workout; while paused,
// BACK leaves. The action bar is black, or white beside a black frame, to stand apart from it.
//
// In a random workout, skipping an exercise doesn't make the workout shorter: another one comes at
// the end instead. Going back takes it away again.
//
// The watch counts the end of an exercise down: a mild buzz 2 seconds before, another 1 second
// before, and a strong one at the end.
//
// One Animation as long as the part keeps the time, and its end starts the next part. While
// paused, another one may move the figure (prv_run_figure).

#include "workout_screen.h"

#include <limits.h>
#include <pebble.h>

#include "app_config.h"
#include "clock_strip.h"
#include "done_screen.h"
#include "figure.h"
#include "workouts.h"

// ---------------------------------------------------------------------------
// Layout
// ---------------------------------------------------------------------------

// Pebble Time 2 and Pebble Round 2 have larger screens than the others.
#define LARGE PBL_IF_RECT_ELSE(PBL_DISPLAY_WIDTH >= 200, PBL_DISPLAY_WIDTH >= 260)

#define FRAME (LARGE ? 22 : 14)          // thickness of the frame
#define SIDE_SPACE 3                     // between the frame and anything inside it

// The other look, a bar along the bottom instead of the frame.
#define BAR PBL_IF_RECT_ELSE(LARGE ? 28 : 20, LARGE ? 44 : 30)  // its height
#define BAR_TOP_SPACE 2                  // above the text, instead of the frame
#define BAR_SIDE_SPACE 8                 // from the edge of the screen to the text and figure
#define BAR_FIGURE_SPACE 4               // between the figure and the bar

// How much of the whole workout is done: a bar, or a second ring. The bar is higher at the top of
// the screen than under the clock, because the edge of the watch hides some of it from the side.
#define PROGRESS (LARGE ? 8 : 5)         // the bar's height under the clock
#define PROGRESS_ALONE PBL_IF_RECT_ELSE(LARGE ? 12 : 8, LARGE ? 20 : 15)  // without the clock
#define PROGRESS_SPACE (LARGE ? 5 : 3)   // between it and the frame
#define PROGRESS_RING (LARGE ? 6 : 4)    // the ring's thickness

// Names use the first font, and the second if that puts them on one line instead of two, or if
// they need too many lines in the first (on Pebble Time Round, more than one, or no room is
// left for the figure).
#define NAME_FONT (LARGE ? FONT_KEY_GOTHIC_28_BOLD : FONT_KEY_GOTHIC_24_BOLD)
#define SMALL_NAME_FONT (LARGE ? FONT_KEY_GOTHIC_24_BOLD : FONT_KEY_GOTHIC_18_BOLD)
#define NAME_ONE_LINE (LARGE ? 40 : 34)  // the most height of a single line
#define NAME_MOST_HEIGHT PBL_IF_RECT_ELSE(LARGE ? 60 : 52, LARGE ? 60 : 30)
#define NEXT_FONT (LARGE ? FONT_KEY_GOTHIC_24_BOLD : FONT_KEY_GOTHIC_18_BOLD)
#define NEXT_HEIGHT (LARGE ? 25 : 18)
// Where the text starts, down from the frame. The fonts leave empty space above the letters.
#define TEXT_TOP PBL_IF_RECT_ELSE(LARGE ? -2 : -4, LARGE ? 5 : 4)
#define ROUND_CLOCK_HEIGHT (LARGE ? 15 : 13)  // moves the text down
#define FIGURE_SPACE (LARGE ? 8 : 5)                   // between the name and the figure

#define NUMBER_FONT (LARGE ? FONT_KEY_LECO_26_BOLD_NUMBERS_AM_PM : FONT_KEY_LECO_20_BOLD_NUMBERS)
#define NUMBER_HEIGHT (LARGE ? 26 : 20)
#define NUMBER_FONT_TOP (LARGE ? 5 : 4)  // empty space above the digits in the font
#define NUMBER_SPACE (LARGE ? 5 : 4)    // between the minutes and the frame
#define UNIT_FONT (LARGE ? FONT_KEY_GOTHIC_18_BOLD : FONT_KEY_GOTHIC_14_BOLD)
#define UNIT_TOP (LARGE ? 4 : 3)         // puts "min" on the baseline of the digits
#define UNIT_GAP 3
// On round screens with the clock, the time left ("7:50") is at the bottom instead.
#define LEFT_FONT (LARGE ? FONT_KEY_GOTHIC_24 : FONT_KEY_GOTHIC_18)
#define LEFT_HEIGHT (LARGE ? 14 : 11)    // of its digits
#define LEFT_SPACE (LARGE ? 5 : 3)       // between the figure and the digits
#define LEFT_FONT_TOP (LARGE ? 10 : 7)   // empty space above the digits in the font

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
static GBitmap *s_dots;        // a tile for the part of the progress bar that is still to come

static int s_workout;
static Exercise s_exercises[MAX_EXERCISES];
static char s_name[NAME_BYTES + 12];    // of the exercise that is shown
static int s_count;
static int s_with_spares;      // the ones after s_count can take the place of skipped ones
static int s_wished;           // how many seconds the whole workout should take
static uint32_t s_spent;       // the time in all parts before this one, in milliseconds

static int s_index;            // the exercise now, or the next one during a rest
static bool s_resting;
static bool s_paused;
static bool s_started;         // false until SELECT starts the workout
static bool s_clock;           // whether the strip is there now
static bool s_bar;             // a bar along the bottom instead of the frame
static bool s_progress;        // how much of the workout is done, at the top
static bool s_seconds;         // the seconds left in this part instead of the time left in all
static uint32_t s_duration;    // of this part, in milliseconds
static uint32_t s_elapsed;
static uint32_t s_start;       // s_elapsed when the animation started (after a pause, not 0)
static Animation *s_animation;
static uint32_t s_extra;       // how far the figure moved before this part or in pauses, in ms
static uint32_t s_extra_start; // s_extra when this pause started

static Figure *s_figure;
static GDrawCommandFrame *s_frame;  // the figure's frame on the screen
static int s_name_top;         // set by prv_layout
static int s_name_height;
static const char *s_name_font;
#if defined(PBL_RECT)
static int s_number_width;    // of "12 min", set by prv_layout
#endif

// ---------------------------------------------------------------------------
// The layout: where the name and the figure go
// ---------------------------------------------------------------------------

// Beside the action bar, everything moves into the width that is left. Round screens keep
// the ring where it is, under the bar, and only leave the same space free on both sides.
static int prv_width(void) {
  return PBL_DISPLAY_WIDTH - PBL_IF_RECT_ELSE(s_paused ? ACTION_BAR_WIDTH : 0, 0);
}

// The room for the second ring, inside the first one.
static int prv_second_ring(void) {
  return PBL_IF_ROUND_ELSE(s_progress && !s_bar, false) ? PROGRESS_SPACE + PROGRESS_RING : 0;
}

// From the edge of the screen to the text and the figure.
static int prv_edge_space(void) {
  return s_bar ? BAR_SIDE_SPACE : FRAME + prv_second_ring() + SIDE_SPACE;
}

static int prv_side_space(void) {
  return PBL_IF_ROUND_ELSE(s_paused ? ACTION_BAR_WIDTH + SIDE_SPACE : prv_edge_space(),
                           prv_edge_space());
}

// Where the frame or the bar at the bottom begins.
static int prv_bottom(void) {
  return PBL_DISPLAY_HEIGHT - (s_bar ? BAR : FRAME + prv_second_ring());
}

// Whether the progress is a bar, not a second ring.
static bool prv_has_progress_bar(void) {
  return s_progress && PBL_IF_ROUND_ELSE(s_bar, true);
}

// The top of the clock. On round screens, it is inside the ring, and as far down without one, but
// higher if the progress bar is under it.
static int prv_clock_top(void) {
  return PBL_IF_ROUND_ELSE(prv_has_progress_bar() ? 2 : FRAME + prv_second_ring(), 0);
}

static GRect prv_progress_box(void) {
  return GRect(0, s_clock ? prv_clock_top() + CLOCK_STRIP_HEIGHT : 0, prv_width(),
               s_clock ? PROGRESS : PROGRESS_ALONE);
}

#if defined(PBL_RECT)
// The top of the frame, under the clock and the progress bar.
static int prv_frame_top(void) {
  if (prv_has_progress_bar()) {
    const GRect box = prv_progress_box();
    return box.origin.y + box.size.h + (s_bar ? 0 : PROGRESS_SPACE);
  }
  return s_clock ? CLOCK_STRIP_HEIGHT : 0;
}
#endif

static int prv_text_top(void) {
#if defined(PBL_ROUND)
  if (prv_has_progress_bar()) {
    const GRect box = prv_progress_box();
    return box.origin.y + box.size.h + SIDE_SPACE + TEXT_TOP;
  }
  return prv_clock_top() + TEXT_TOP + (s_clock ? ROUND_CLOCK_HEIGHT : 0);
#else
  return prv_frame_top() + (s_bar ? BAR_TOP_SPACE : FRAME) + TEXT_TOP;
#endif
}

static GRect prv_text_box(int top, int height) {
  const int space = prv_side_space();
  return GRect(space, top, prv_width() - 2 * space, height);
}

// On round screens, text keeps clear of the ring by itself.
static GTextAttributes *prv_text_attributes(void) {
  GTextAttributes *attributes = graphics_text_attributes_create();
#if defined(PBL_ROUND)
  graphics_text_attributes_enable_screen_text_flow(attributes, prv_edge_space());
#endif
  return attributes;
}

// The time left in the whole workout.
static int prv_seconds_left(void) {
  int seconds = (s_duration - s_elapsed + 999) / 1000;
  if (s_resting) {
    seconds += s_exercises[s_index].seconds;
  }
  for (int i = s_index + 1; i < s_count; i++) {
    seconds += workouts_rest_before(&s_exercises[i]) + s_exercises[i].seconds;
  }
  return seconds;
}

static bool prv_has_spares(void) {
  return s_with_spares > 0;
}

static int prv_seconds_in_all(void) {
  if (prv_has_spares()) {
    return (s_spent + s_elapsed) / 1000 + prv_seconds_left();  // the list may have changed
  }
  int seconds = s_exercises[0].seconds;
  for (int i = 1; i < s_count; i++) {
    seconds += workouts_rest_before(&s_exercises[i]) + s_exercises[i].seconds;
  }
  return seconds;
}

static int prv_minutes_left(void) {
  const int seconds = prv_seconds_left();
  return seconds < 60 ? 1 : (seconds + 30) / 60;
}

// Whether there is a number under the figure: the seconds, or the minutes if they aren't in
// the strip.
static bool prv_has_number(void) {
  return s_seconds || !s_clock;
}

static int prv_number(void) {
  return s_seconds ? (int)(s_duration - s_elapsed + 999) / 1000 : prv_minutes_left();
}

static int prv_text_width(const char *text, const char *font) {
  return graphics_text_layout_get_content_size(
      text, fonts_get_system_font(font), GRect(0, 0, PBL_DISPLAY_WIDTH, 60),
      GTextOverflowModeWordWrap, GTextAlignmentLeft).w;
}

static int prv_measure_number(void) {
  char digits[12];
  snprintf(digits, sizeof(digits), "%d", prv_number());
  if (s_seconds) {
    return prv_text_width(digits, NUMBER_FONT);
  }
  return prv_text_width(digits, NUMBER_FONT) + UNIT_GAP + prv_text_width("min", UNIT_FONT);
}

// The top of the digits of the time left, with a little space above them. With the strip on
// rectangular screens they are up there, and the figure may use the corner.
static int prv_number_top(void) {
  if (!prv_has_number()) {
    return prv_bottom() -
           PBL_IF_RECT_ELSE(0, NUMBER_SPACE + 2 + LEFT_HEIGHT + LEFT_SPACE);
  }
  return prv_bottom() - NUMBER_SPACE - NUMBER_HEIGHT - PBL_IF_RECT_ELSE(0, 2);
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

#if defined(PBL_RECT)
static int prv_number_right(void) {
  return prv_width() - (s_bar ? BAR_SIDE_SPACE : FRAME + NUMBER_SPACE);
}
#endif

// Where the figure may be in row y: inside the frame and clear of the time left.
static bool prv_figure_room(int y, int *left, int *right) {
#if defined(PBL_RECT)
  *left = prv_edge_space();
  *right = prv_width() - prv_edge_space();
  if (y >= prv_number_top()) {
    *right = prv_number_right() - s_number_width - 4;
  }
  return y < prv_bottom();
#else
  const int radius = PBL_DISPLAY_WIDTH / 2 - prv_edge_space();
  const int away = y - PBL_DISPLAY_HEIGHT / 2;
  if (away <= -radius || away >= radius || y >= prv_number_top()) {
    return false;
  }
  const int half = prv_square_root(radius * radius - away * away);
  const int most = PBL_DISPLAY_WIDTH / 2 - prv_side_space();
  *left = PBL_DISPLAY_WIDTH / 2 - (half < most ? half : most);
  *right = PBL_DISPLAY_WIDTH / 2 + (half < most ? half : most);
  return true;
#endif
}

static int prv_measure_text(const char *text, const char *font, int top) {
  GTextAttributes *attributes = prv_text_attributes();
  const int height = graphics_text_layout_get_content_size_with_attributes(
      text, fonts_get_system_font(font),
      prv_text_box(top, PBL_DISPLAY_HEIGHT), GTextOverflowModeWordWrap, GTextAlignmentCenter,
      attributes).h;
  graphics_text_attributes_destroy(attributes);
  return height;
}

// Without this, "push-ups" could be split into "push" and "-ups" on two lines: an invisible
// "word joiner" before each hyphen.
static void prv_keep_hyphens(char *name, size_t size) {
  for (char *at = strchr(name, '-'); at && strlen(name) + 4 <= size; at = strchr(at + 4, '-')) {
    memmove(at + 3, at, strlen(at) + 1);
    memcpy(at, "\u2060", 3);
  }
}

// Loads the figure in the largest size that fits under the name.
static Figure *prv_load_figure(const Exercise *exercise) {
  return figure_create(exercise->figure, exercise->side == SIDE_RIGHT, s_resting,
                       s_name_top + s_name_height + FIGURE_SPACE,
                       prv_bottom() - (s_bar ? BAR_FIGURE_SPACE : 2), prv_figure_room);
}

// Works out the layout for this part, and loads the figure in the size that fits. Called
// whenever the name, the part or the width changes.
static void prv_layout(void) {
  const Exercise *exercise = &s_exercises[s_index];
  figure_destroy(s_figure);
  s_figure = NULL;
  s_frame = NULL;

  s_name_top = prv_text_top() + (s_resting ? NEXT_HEIGHT : 0);
  s_name_font = NAME_FONT;
  workouts_write_name(exercise, s_name);
  prv_keep_hyphens(s_name, sizeof(s_name));
  s_name_height = prv_measure_text(s_name, s_name_font, s_name_top);
  if (s_name_height > NAME_ONE_LINE && exercise->figure) {
    const int small_height = prv_measure_text(s_name, SMALL_NAME_FONT, s_name_top);
    if (small_height <= NAME_ONE_LINE || s_name_height > NAME_MOST_HEIGHT) {
      s_name_font = SMALL_NAME_FONT;
      s_name_height = small_height;
    }
  }
#if defined(PBL_RECT)
  s_number_width = prv_measure_number();
#endif
  if (exercise->figure) {
    s_figure = prv_load_figure(exercise);
    if (ALL_WORKOUTS && !s_figure && s_resting) {
      // The name leaves no room for the figure. The exercise itself shows the whole name, so
      // here it gets one line if that helps, and the end of it becomes "...". Not in 7 Min
      // Workout, which stays as it is.
      const char *whole_font = s_name_font;
      const int whole_height = s_name_height;
      s_name_font = SMALL_NAME_FONT;
      s_name_height = prv_measure_text("A", s_name_font, s_name_top);
      s_figure = prv_load_figure(exercise);
      if (!s_figure) {
        s_name_font = whole_font;
        s_name_height = whole_height;
      }
    }
  }
  layer_mark_dirty(s_layer);
}

// ---------------------------------------------------------------------------
// Drawing
// ---------------------------------------------------------------------------

// The colour of the frame or bar: white during a rest, or as set on the phone.
static GColor prv_color(void) {
  return s_resting ? GColorWhite : PBL_IF_COLOR_ELSE(workouts_color(), GColorBlack);
}

// The same for the whole workout, less strong: one shade lighter, or darker than white.
// Black-and-white watches have no shades.
static GColor prv_progress_color(void) {
  GColor color = prv_color();
#if defined(PBL_COLOR)
  if (s_resting) {
    return GColorLightGray;
  }
  color.r += color.r < 3 ? 1 : 0;
  color.g += color.g < 2 ? 1 : 0;  // light green would be hard to see on white
  color.b += color.b < 3 ? 1 : 0;
#endif
  return color;
}

// Gives one of our images another colour. They have one colour and transparent parts.
static void prv_tint(GBitmap *image, GColor color) {
  GColor *palette = gbitmap_get_palette(image);
  for (int i = 0; i < 2; i++) {
    if (palette[i].a != 0) {
      palette[i] = color;
    }
  }
}

// What is left of the frame. "left" goes down from "whole" to 0.
static void prv_draw_frame(GContext *ctx, uint32_t left, uint32_t whole) {
  graphics_context_set_fill_color(ctx, prv_color());
#if defined(PBL_ROUND)
  // One pixel larger than the screen, or a thin line stays outside the ring.
  graphics_fill_radial(ctx, GRect(-1, -1, PBL_DISPLAY_WIDTH + 2, PBL_DISPLAY_HEIGHT + 2),
                       GOvalScaleModeFitCircle, FRAME + 1, 0,
                       (int32_t)((uint64_t)TRIG_MAX_ANGLE * left / whole));
#else
  // Five straight pieces, clockwise from 12 o'clock. Each owns one corner, so the moving
  // end is always a straight cut.
  const int w = prv_width();
  const int top = prv_frame_top();
  const int h = PBL_DISPLAY_HEIGHT - top;
  const int lengths[] = { w - w / 2, h - FRAME, w - FRAME, h - FRAME, w / 2 - FRAME };
  int length = (int)((uint64_t)(2 * w + 2 * h - 4 * FRAME) * left / whole);
  for (int i = 0; i < 5 && length > 0; i++) {
    const int part = length < lengths[i] ? length : lengths[i];
    const GRect pieces[] = {
      GRect(w / 2, top, part, FRAME),
      GRect(w - FRAME, top + FRAME, FRAME, part),
      GRect(w - FRAME - part, top + h - FRAME, part, FRAME),
      GRect(0, top + h - FRAME - part, FRAME, part),
      GRect(FRAME, top, part, FRAME),
    };
    graphics_fill_rect(ctx, pieces[i], 0, GCornerNone);
    length -= part;
  }
#endif
}

// Where a bar begins whose inner edge is in row y. On round screens, it is only as wide as the
// screen is there.
static int prv_bar_left(int y) {
#if defined(PBL_ROUND)
  const int radius = PBL_DISPLAY_WIDTH / 2;
  return radius - prv_square_root(radius * radius - (y - radius) * (y - radius));
#else
  return 0;
#endif
}

// The bar. Its moving end goes from left to right: during an exercise the bar gets shorter,
// and during a rest it grows until the exercise starts.
static void prv_draw_bar(GContext *ctx, uint32_t elapsed, uint32_t whole) {
  const int top = prv_bottom();
  const int left = prv_bar_left(top);
  const int width = prv_width() - 2 * left;
  const int end = (int)((uint64_t)width * elapsed / whole);
  graphics_context_set_fill_color(ctx, prv_color());
  graphics_fill_rect(ctx, s_resting ? GRect(left, top, end, BAR)
                                    : GRect(left + end, top, width - end, BAR), 0, GCornerNone);
}

// How much of the workout is done, and dots for what is left. The dots are a tile over the whole
// bar, in the colour of the background, and the part that is done goes on top.
static void prv_draw_progress(GContext *ctx) {
  const int whole = prv_seconds_in_all();
  const int done = whole - prv_seconds_left();
  graphics_context_set_fill_color(ctx, prv_progress_color());
#if defined(PBL_ROUND)
  if (!s_bar) {
    // What is left is only a thin line: dots are too coarse for a ring.
    const int inset = FRAME + PROGRESS_SPACE;
    const GRect box = GRect(inset, inset, PBL_DISPLAY_WIDTH - 2 * inset,
                            PBL_DISPLAY_HEIGHT - 2 * inset);
    graphics_fill_radial(ctx, box, GOvalScaleModeFitCircle, 1, 0, TRIG_MAX_ANGLE);
    graphics_fill_radial(ctx, box, GOvalScaleModeFitCircle, PROGRESS_RING, 0,
                         TRIG_MAX_ANGLE * done / whole);
    return;
  }
#endif
  GRect bar = prv_progress_box();
  bar.origin.x = prv_bar_left(bar.origin.y + bar.size.h);
  bar.size.w -= 2 * bar.origin.x;
  graphics_fill_rect(ctx, bar, 0, GCornerNone);
  graphics_context_set_compositing_mode(ctx, GCompOpSet);
  prv_tint(s_dots, s_resting ? GColorBlack : GColorWhite);
  graphics_draw_bitmap_in_rect(ctx, s_dots, bar);
  bar.size.w = bar.size.w * done / whole;
  graphics_fill_rect(ctx, bar, 0, GCornerNone);
}

static void prv_draw_text(GContext *ctx, const char *text, const char *font, int top, int height) {
  GTextAttributes *attributes = prv_text_attributes();
  graphics_draw_text(ctx, text, fonts_get_system_font(font), prv_text_box(top, height),
                     GTextOverflowModeTrailingEllipsis, GTextAlignmentCenter, attributes);
  graphics_text_attributes_destroy(attributes);
}

static void prv_draw_number(GContext *ctx) {
  char digits[12];
  snprintf(digits, sizeof(digits), "%d", prv_number());
  const int width = prv_measure_number();
  const int x = PBL_IF_RECT_ELSE(prv_number_right() - width,
                                 (PBL_DISPLAY_WIDTH - width) / 2);
  const int digits_width = prv_text_width(digits, NUMBER_FONT);
  const int y = prv_number_top();
  graphics_draw_text(ctx, digits, fonts_get_system_font(NUMBER_FONT),
                     GRect(x, y - NUMBER_FONT_TOP, digits_width + 4, NUMBER_HEIGHT + 12),
                     GTextOverflowModeWordWrap, GTextAlignmentLeft, NULL);
  if (s_seconds) {
    return;
  }
  graphics_draw_text(ctx, "min", fonts_get_system_font(UNIT_FONT),
                     GRect(x + digits_width + UNIT_GAP, y + UNIT_TOP, PBL_DISPLAY_WIDTH, 24),
                     GTextOverflowModeWordWrap, GTextAlignmentLeft, NULL);
}

static void prv_draw(Layer *layer, GContext *ctx) {
  const GColor text_color = s_resting ? GColorWhite : GColorBlack;
  graphics_context_set_fill_color(ctx, s_resting ? GColorBlack : GColorWhite);
  graphics_fill_rect(ctx, layer_get_bounds(layer), 0, GCornerNone);
  if (s_bar) {
    prv_draw_bar(ctx, s_elapsed, s_duration);
  } else {
    prv_draw_frame(ctx, s_duration - s_elapsed, s_duration);
  }
  if (s_progress) {
    prv_draw_progress(ctx);
  }
  if (s_clock) {
    char left[16];
    const int seconds = prv_seconds_left();
    snprintf(left, sizeof(left), "%d:%02d", seconds / 60, seconds % 60);
    clock_strip_draw(ctx, GRect(0, prv_clock_top(), prv_width(), CLOCK_STRIP_HEIGHT),
                     text_color, left);
#if defined(PBL_ROUND)
    if (!s_seconds) {
      graphics_draw_text(ctx, left, fonts_get_system_font(LEFT_FONT),
                         GRect(0, prv_number_top() + LEFT_SPACE - LEFT_FONT_TOP,
                               PBL_DISPLAY_WIDTH, 30),
                         GTextOverflowModeWordWrap, GTextAlignmentCenter, NULL);
    }
#endif
  }

  graphics_context_set_text_color(ctx, text_color);
  if (s_resting) {
    const bool is_long = workouts_rest_is_long(&s_exercises[s_index]);
    graphics_draw_text(ctx, is_long ? "LONG REST" : "NEXT", fonts_get_system_font(NEXT_FONT),
                       prv_text_box(prv_text_top(), NEXT_HEIGHT + 8),
                       GTextOverflowModeWordWrap, GTextAlignmentCenter, NULL);
  }
  int name_top = s_name_top;
  if (!s_exercises[s_index].figure) {
    // Without a figure, the name stands in the middle.
    const int space = prv_number_top() - name_top - s_name_height;
    name_top += space > 0 ? space / 2 : 0;
  }
  prv_draw_text(ctx, s_name, s_name_font, name_top, s_name_height + 8);
  if (s_figure && s_frame) {
    figure_draw(ctx, s_figure, s_frame);
  }
  if (prv_has_number()) {
    prv_draw_number(ctx);
  }
}

// ---------------------------------------------------------------------------
// Time
// ---------------------------------------------------------------------------

static void prv_begin(int index, bool resting);
static void prv_step(bool ahead);

static void prv_show_frame(void) {
  if (s_figure) {
    s_frame = figure_frame_at(s_figure, s_elapsed + s_extra);
  }
  layer_mark_dirty(s_layer);
}

// Whether this much time was left between two moments of this part ("before" is the earlier one).
static bool prv_passed(uint32_t before, uint32_t left) {
  return s_duration - before > left && s_duration - s_elapsed <= left;
}

// Apps can't set how strong a buzz is, but a short one feels milder.
static void prv_buzz_mildly(void) {
  static const uint32_t pattern[] = { 100 };
  vibes_enqueue_custom_pattern((VibePattern) { .durations = pattern, .num_segments = 1 });
}

static void prv_update(Animation *animation, const AnimationProgress progress) {
  const uint32_t before = s_elapsed;
  s_elapsed = s_start + (uint32_t)((uint64_t)(s_duration - s_start) * progress /
                                   ANIMATION_NORMALIZED_MAX);
  if (!s_resting && (prv_passed(before, 2000) || prv_passed(before, 1000))) {
    prv_buzz_mildly();
  }
  if (s_elapsed / REDRAW_MS != before / REDRAW_MS) {
    prv_show_frame();
  }
}

static const AnimationImplementation s_implementation = { .update = prv_update };

static void prv_stopped(Animation *animation, bool finished, void *context) {
  s_animation = NULL;
  if (!finished) {
    return;  // paused, or the screen was closed
  }
  const bool work_next = s_resting;
  const uint32_t moved = s_elapsed + s_extra;
  prv_step(true);
  if (work_next) {
    s_extra = moved;  // the figure moves on from "NEXT" (after a button, it starts again)
    prv_show_frame();
  }
  // As a flick of the wrist would: only for a moment, and only if the watch's own backlight
  // settings allow it (with the ambient light sensor on, only in the dark).
  light_enable_interaction();
  if (work_next) {
    vibes_double_pulse();
  } else {
    vibes_long_pulse();
  }
}

static void prv_update_figure(Animation *animation, const AnimationProgress progress) {
  const uint32_t before = s_extra;
  s_extra = s_extra_start + (uint32_t)((uint64_t)figure_duration(s_figure) * progress /
                                       ANIMATION_NORMALIZED_MAX);
  if (s_extra / REDRAW_MS != before / REDRAW_MS) {
    prv_show_frame();
  }
}

static const AnimationImplementation s_figure_implementation = { .update = prv_update_figure };

// Moves the figure while the time stands still, over and over.
static void prv_run_figure(void) {
  s_extra_start = s_extra;
  s_animation = animation_create();
  animation_set_implementation(s_animation, &s_figure_implementation);
  animation_set_curve(s_animation, AnimationCurveLinear);
  animation_set_duration(s_animation, figure_duration(s_figure));
  animation_set_play_count(s_animation, ANIMATION_PLAY_COUNT_INFINITE);
  animation_schedule(s_animation);
}

static void prv_run_time(void) {
  s_start = s_elapsed;
  s_animation = animation_create();
  animation_set_implementation(s_animation, &s_implementation);
  animation_set_curve(s_animation, AnimationCurveLinear);
  animation_set_duration(s_animation, s_duration - s_elapsed);
  animation_set_handlers(s_animation, (AnimationHandlers) { .stopped = prv_stopped }, NULL);
  animation_schedule(s_animation);
}

static void prv_stop(void) {
  if (s_animation) {
    animation_unschedule(s_animation);
    s_animation = NULL;
  }
}

// White beside a black frame, or else black.
static void prv_color_action_bar(void) {
  const bool white = gcolor_equal(prv_color(), GColorBlack);
  GBitmap *icons[] = { s_icon_previous, s_icon_resume, s_icon_next };
  for (int i = 0; i < 3; i++) {
    prv_tint(icons[i], white ? GColorBlack : GColorWhite);
  }
  action_bar_layer_set_background_color(s_action_bar, white ? GColorWhite : GColorBlack);
}

// Lays out the screen and sets in motion what should move.
static void prv_show(void) {
  if (s_paused) {
    prv_color_action_bar();
  }
  prv_layout();
  prv_show_frame();
  if (!s_paused) {
    prv_run_time();
  } else if (s_figure && (!s_started || workouts_move_paused())) {
    prv_run_figure();
  }
}

// Starts the rest before an exercise, or its work. While paused, it only shows it.
static void prv_begin(int index, bool resting) {
  prv_stop();
  s_spent += s_elapsed;
  s_index = index;
  const int rest = resting ? workouts_rest_before(&s_exercises[index]) : 0;
  s_resting = rest > 0;
  s_duration = 1000 * (s_resting ? rest : s_exercises[index].seconds);
  s_elapsed = 0;
  s_extra = 0;
  prv_show();
}

// Moves the end of the workout, so that it still takes as long as it should when it goes on with
// this part. After an exercise is skipped, that is one exercise later.
static void prv_move_end(int index, bool resting) {
  int seconds = (s_spent + s_elapsed + 500) / 1000;
  // It can end right here if the part that comes would be a new exercise, but not between two sides.
  const bool can_end = resting && index > s_index && s_exercises[s_index].side != SIDE_LEFT;
  int least_off = can_end ? abs(s_wished - seconds) : INT_MAX;
  s_count = index;
  for (int i = index; i < s_with_spares; i++) {
    seconds += (i > index || resting ? workouts_rest_before(&s_exercises[i]) : 0) +
               s_exercises[i].seconds;
    const int off = abs(s_wished - seconds);
    if (s_exercises[i].side != SIDE_LEFT && off <= least_off) {
      s_count = i + 1;
      least_off = off;
    }
  }
}

// Marks the exercise that is left now as skipped if less than half of it is done. The ones that
// come (again) aren't.
static void prv_mark_skipped(int index) {
  if (!s_resting) {
    s_exercises[s_index].skipped = 2 * s_elapsed < s_duration;
  }
  for (int i = index; i < s_with_spares; i++) {
    s_exercises[i].skipped = false;
  }
  workouts_mark_long_rests(s_exercises, s_with_spares);
}

// Goes to the next part or the one before. After the last one, the workout is done; before
// the first one, it starts again.
static void prv_step(bool ahead) {
  int index = s_index;
  bool resting = false;
  if (ahead && !s_resting) {
    index++;
    resting = true;
  } else if (!ahead && !s_resting && index > 0 && workouts_rest_before(&s_exercises[index]) > 0) {
    resting = true;
  } else if (!ahead && index > 0) {
    index--;
  }
  if (prv_has_spares()) {
    prv_mark_skipped(index);
    prv_move_end(index, resting);
  }
  if (index < s_count) {
    prv_begin(index, resting);
  } else {
    done_screen_open(s_workout);
    window_stack_remove(s_window, false);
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

static void prv_read_settings(void) {
  s_clock = workouts_show_clock(s_paused);
  s_bar = workouts_show_bar();
  s_progress = workouts_show_progress();
  s_seconds = workouts_show_seconds();
}

static void prv_set_paused(bool paused) {
  prv_stop();
  s_paused = paused;
  prv_read_settings();
  if (paused) {
    // A new one each time: a bar that is taken away while its button is down keeps that
    // icon in its pressed place.
    s_action_bar = action_bar_layer_create();
    action_bar_layer_set_icon(s_action_bar, BUTTON_ID_UP, s_icon_previous);
    action_bar_layer_set_icon(s_action_bar, BUTTON_ID_SELECT, s_icon_resume);
    action_bar_layer_set_icon(s_action_bar, BUTTON_ID_DOWN, s_icon_next);
    action_bar_layer_add_to_window(s_action_bar, s_window);
    action_bar_layer_set_click_config_provider(s_action_bar, prv_paused_clicks);
  } else {
    s_started = true;
    prv_remove_action_bar();
    window_set_click_config_provider(s_window, prv_running_clicks);
  }
  prv_show();  // the action bar takes a part of the width, and the clock of the height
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

static void prv_read_workout(void) {
  int all;
  s_count = workouts_get_exercises(s_workout, s_exercises, &all);
  s_with_spares = 0;
  s_spent = 0;
  s_duration = 1000 * s_exercises[0].seconds;
  s_wished = prv_seconds_in_all();
  s_with_spares = all > s_count ? all : 0;
}

static void prv_load(Window *window) {
  Layer *root = window_get_root_layer(window);
  s_layer = layer_create(layer_get_bounds(root));
  layer_set_update_proc(s_layer, prv_draw);
  layer_add_child(root, s_layer);

  s_icon_previous = gbitmap_create_with_resource(RESOURCE_ID_ICON_PREVIOUS);
  s_icon_resume = gbitmap_create_with_resource(RESOURCE_ID_ICON_RESUME);
  s_icon_next = gbitmap_create_with_resource(RESOURCE_ID_ICON_NEXT);
  s_dots = gbitmap_create_with_resource(RESOURCE_ID_DOTS);

  prv_read_workout();
  s_index = 0;
  s_resting = false;
  s_elapsed = 0;
  s_extra = 0;
  s_started = false;
  prv_set_paused(true);
}

static void prv_unload(Window *window) {
  prv_stop();
  prv_remove_action_bar();
  gbitmap_destroy(s_icon_previous);
  gbitmap_destroy(s_icon_resume);
  gbitmap_destroy(s_icon_next);
  gbitmap_destroy(s_dots);
  figure_destroy(s_figure);
  s_figure = NULL;
  s_frame = NULL;
  layer_destroy(s_layer);
  window_destroy(window);
  s_window = NULL;
}

void workout_screen_refresh(void) {
  if (!s_window) {
    return;
  }
  prv_stop();
  prv_read_settings();
  if (!s_started && s_index == 0) {
    prv_read_workout();  // the exercises may be longer or shorter now
  }
  prv_show();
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
