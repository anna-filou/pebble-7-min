// Moving figures. The files are Pebble Draw Command sequences (resources/figures/, made by
// tools/export-figures.py), so the watch's own code loads and draws them. What this adds is
// the size: the sequence is measured over all its frames and every point is scaled once,
// right after loading, so one file serves every screen and every length of name.

#include "figure.h"

// The files' units: 4 for 1 unit of the drawing (SCALE in export-figures.py), in which a
// standing person is about 104 high. Points are in eighths of a file unit.
#define FILE_UNIT 4
#define POINT_UNIT (FILE_UNIT * 8)

// Sizes tried, in hundredths of a pixel for 1 unit of the drawing. Most exercises fit at the
// largest, so it looks like the same person throughout.
#define LARGEST (PBL_DISPLAY_HEIGHT / 2)
#define SMALLEST 40

// The rows measured, in units of the drawing: from above a raised dumbbell to below the floor.
#define ROW_MIN (-40)
#define ROW_COUNT 150
#define NOTHING 32000

struct Figure {
  GDrawCommandSequence *sequence;
  uint32_t duration;
};

typedef struct {
  // How far the figure ever reaches to the left and right in each row.
  int16_t left[ROW_COUNT];
  int16_t right[ROW_COUNT];
  bool mirror;
  bool white;
  // The scale and place chosen.
  int scale;
  int x;
  int y;
} Fit;

static int prv_mirrored(const Fit *fit, int x) {
  return fit->mirror ? 100 * POINT_UNIT - x : x;
}

// Rounds down also below zero, unlike "/".
static int prv_floor_div(int a, int b) {
  return a >= 0 ? a / b : -((b - 1 - a) / b);
}

// Where the line from a to b (in points) is when it passes height y; its end if it doesn't.
static int prv_x_at(GPoint a, GPoint b, int y) {
  if (a.y == b.y || y <= a.y) {
    return a.x;
  }
  return y >= b.y ? b.x : a.x + (b.x - a.x) * (y - a.y) / (b.y - a.y);
}

// Adds a line with round ends to the rows it passes.
static void prv_measure_line(Fit *fit, GPoint a, GPoint b, int radius) {
  if (a.y > b.y) {
    const GPoint swap = a;
    a = b;
    b = swap;
  }
  const int first = prv_floor_div(a.y - radius, POINT_UNIT);
  const int last = prv_floor_div(b.y + radius, POINT_UNIT);
  for (int row = first; row <= last; row++) {
    if (row < ROW_MIN || row >= ROW_MIN + ROW_COUNT) {
      continue;
    }
    const int x1 = prv_x_at(a, b, row * POINT_UNIT - radius);
    const int x2 = prv_x_at(a, b, (row + 1) * POINT_UNIT + radius);
    // A level line crosses the row from end to end.
    const int from = a.y == b.y ? b.x : x2;
    const int left = prv_floor_div((x1 < from ? x1 : from) - radius, POINT_UNIT);
    const int right = prv_floor_div((x1 > from ? x1 : from) + radius, POINT_UNIT) + 1;
    int16_t *l = &fit->left[row - ROW_MIN];
    int16_t *r = &fit->right[row - ROW_MIN];
    *l = left < *l ? left : *l;
    *r = right > *r ? right : *r;
  }
}

static bool prv_measure_command(GDrawCommand *command, uint32_t index, void *context) {
  Fit *fit = context;
  if (gdraw_command_get_stroke_color(command).argb == GColorWhiteARGB8) {
    return true;  // only an edge
  }
  const int radius = gdraw_command_get_stroke_width(command) * 8 / 2;
  const int count = gdraw_command_get_num_points(command);
  GPoint previous = gdraw_command_get_point(
      command, gdraw_command_get_path_open(command) ? 0 : count - 1);
  previous.x = prv_mirrored(fit, previous.x);
  for (int i = 0; i < count; i++) {
    GPoint point = gdraw_command_get_point(command, i);
    point.x = prv_mirrored(fit, point.x);
    prv_measure_line(fit, previous, point, radius);
    previous = point;
  }
  return true;
}

// Whether the figure fits at this scale with its lowest row at "bottom". Sets fit->x: in
// the middle if it can be, and otherwise moved over just enough.
static bool prv_try(Fit *fit, int first, int last, int scale, int top, int bottom,
                    FigureRoomFunc room) {
  const int y = bottom - prv_floor_div((last + 1) * scale + 99, 100);
  if (y + prv_floor_div(first * scale, 100) < top) {
    return false;
  }
  int min_x = -NOTHING, max_x = NOTHING;
  int reach_left = NOTHING, reach_right = -NOTHING, room_left = NOTHING, room_right = -NOTHING;
  for (int row = first; row <= last; row++) {
    if (fit->right[row - ROW_MIN] == -NOTHING) {
      continue;
    }
    const int left = prv_floor_div(fit->left[row - ROW_MIN] * scale, 100);
    const int right = prv_floor_div(fit->right[row - ROW_MIN] * scale + 99, 100);
    reach_left = left < reach_left ? left : reach_left;
    reach_right = right > reach_right ? right : reach_right;
    const int from = y + prv_floor_div(row * scale, 100);
    const int to = y + prv_floor_div((row + 1) * scale, 100);
    for (int line = from; line <= to; line++) {
      int l, r;
      if (!room(line, &l, &r)) {
        return false;
      }
      min_x = l - left > min_x ? l - left : min_x;
      max_x = r - right < max_x ? r - right : max_x;
      room_left = l < room_left ? l : room_left;
      room_right = r > room_right ? r : room_right;
    }
  }
  if (min_x > max_x) {
    return false;
  }
  const int middle = (room_left + room_right - reach_left - reach_right) / 2;
  fit->x = middle < min_x ? min_x : middle > max_x ? max_x : middle;
  fit->y = y;
  fit->scale = scale;
  return true;
}

static bool prv_find_fit(Fit *fit, int top, int bottom, FigureRoomFunc room) {
  int first = ROW_COUNT, last = -1;
  for (int row = 0; row < ROW_COUNT; row++) {
    if (fit->right[row] != -NOTHING) {
      first = row < first ? row : first;
      last = row;
    }
  }
  for (int scale = LARGEST; scale >= SMALLEST; scale--) {
    // On the floor of the space first, then higher up, to clear the seconds in the corner.
    for (int up = 0; up < bottom - top; up += 2) {
      if (prv_try(fit, first + ROW_MIN, last + ROW_MIN, scale, top, bottom - up, room)) {
        return true;
      }
    }
  }
  return false;
}

static int prv_whole_pixel(int value) {
  return prv_floor_div(value + 4, 8) * 8;
}

// The watch sometimes draws a stray dash beside a thick line that is almost upright or almost
// flat, level with an end that lies between two rows or columns of pixels. Such ends go to a
// whole row or column.
static void prv_snap_straight_lines(GDrawCommand *command) {
  const int count = gdraw_command_get_num_points(command);
  for (int i = 0; i < count; i++) {
    const int next = (i + 1) % count;
    GPoint a = gdraw_command_get_point(command, i);
    GPoint b = gdraw_command_get_point(command, next);
    const int across = abs(b.x - a.x);
    const int down = abs(b.y - a.y);
    if (across * 5 < down) {
      a.y = prv_whole_pixel(a.y);
      b.y = prv_whole_pixel(b.y);
    } else if (down * 5 < across) {
      a.x = prv_whole_pixel(a.x);
      b.x = prv_whole_pixel(b.x);
    } else {
      continue;
    }
    gdraw_command_set_point(command, i, a);
    gdraw_command_set_point(command, next, b);
  }
}

// The colours of a white figure on black: everything the other way round.
static GColor prv_reversed(GColor color) {
  if (gcolor_equal(color, GColorBlack)) {
    return GColorWhite;
  }
  if (gcolor_equal(color, GColorWhite)) {
    return GColorBlack;
  }
  return gcolor_equal(color, GColorLightGray) ? GColorDarkGray : color;
}

static bool prv_scale_command(GDrawCommand *command, uint32_t index, void *context) {
  const Fit *fit = context;
  const int count = gdraw_command_get_num_points(command);
  for (int i = 0; i < count; i++) {
    const GPoint point = gdraw_command_get_point(command, i);
    const int half = 50 * FILE_UNIT;
    gdraw_command_set_point(
        command, i,
        GPoint(fit->x * 8 + prv_floor_div(prv_mirrored(fit, point.x) * fit->scale + half, 100 * FILE_UNIT),
               fit->y * 8 + prv_floor_div(point.y * fit->scale + half, 100 * FILE_UNIT)));
  }
  prv_snap_straight_lines(command);
  if (fit->white) {
    gdraw_command_set_stroke_color(command, prv_reversed(gdraw_command_get_stroke_color(command)));
    gdraw_command_set_fill_color(command, prv_reversed(gdraw_command_get_fill_color(command)));
  }
  const int width = gdraw_command_get_stroke_width(command);
  if (width > 0) {
    gdraw_command_set_stroke_width(command, (width * fit->scale + 50 * FILE_UNIT) / (100 * FILE_UNIT));
  }
  return true;
}

static void prv_for_all_commands(GDrawCommandSequence *sequence, GDrawCommandListIteratorCb callback,
                                 Fit *fit) {
  const int count = gdraw_command_sequence_get_num_frames(sequence);
  for (int i = 0; i < count; i++) {
    GDrawCommandFrame *frame = gdraw_command_sequence_get_frame_by_index(sequence, i);
    gdraw_command_list_iterate(gdraw_command_frame_get_command_list(frame), callback, fit);
  }
}

Figure *figure_create(uint32_t resource_id, bool mirror, bool white, int top, int bottom,
                      FigureRoomFunc room) {
  Fit *fit = malloc(sizeof(Fit));
  Figure *figure = malloc(sizeof(Figure));
  GDrawCommandSequence *sequence = gdraw_command_sequence_create_with_resource(resource_id);
  bool ready = fit && figure && sequence;
  if (ready) {
    fit->mirror = mirror;
    fit->white = white;
    for (int row = 0; row < ROW_COUNT; row++) {
      fit->left[row] = NOTHING;
      fit->right[row] = -NOTHING;
    }
    prv_for_all_commands(sequence, prv_measure_command, fit);
    ready = prv_find_fit(fit, top, bottom, room);
  }
  if (ready) {
    prv_for_all_commands(sequence, prv_scale_command, fit);
    figure->sequence = sequence;
    figure->duration = gdraw_command_sequence_get_total_duration(sequence);
  } else {
    APP_LOG(APP_LOG_LEVEL_WARNING, "No memory or no room for figure %d", (int)resource_id);
    if (sequence) {
      gdraw_command_sequence_destroy(sequence);
    }
    free(figure);
    figure = NULL;
  }
  free(fit);
  return figure;
}

void figure_destroy(Figure *figure) {
  if (figure) {
    gdraw_command_sequence_destroy(figure->sequence);
    free(figure);
  }
}

uint32_t figure_duration(const Figure *figure) {
  return figure->duration;
}

GDrawCommandFrame *figure_frame_at(const Figure *figure, uint32_t elapsed_ms) {
  return gdraw_command_sequence_get_frame_by_elapsed(figure->sequence,
                                                     elapsed_ms % figure->duration);
}

void figure_draw(GContext *ctx, const Figure *figure, GDrawCommandFrame *frame) {
  gdraw_command_frame_draw(ctx, figure->sequence, frame, GPointZero);
}
