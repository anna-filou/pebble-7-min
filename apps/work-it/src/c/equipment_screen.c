#include "equipment_screen.h"

#include <pebble.h>

#include "app.h"
#include "list.h"
#include "workouts.h"

// The ones that exercises can use. Another one also needs its exercises (tools/exercise_list.py)
// and its switch on the phone (config.js and phone.js).
static const struct {
  const char *name;
  int bit;
} s_equipment[] = {
  { "Bodyweight", EQUIPMENT_NO_BODYWEIGHT },  // the switch is on without the bit
  { "Dumbbells", EQUIPMENT_DUMBBELLS },
  { "Kettlebell", EQUIPMENT_KETTLEBELL },
  { "Short band", EQUIPMENT_SHORT_BAND },
  { "Long band", EQUIPMENT_LONG_BAND },
};

static List s_list;

static bool prv_is_on(int i) {
  const bool has_bit = workouts_equipment() & s_equipment[i].bit;
  return s_equipment[i].bit == EQUIPMENT_NO_BODYWEIGHT ? !has_bit : has_bit;
}

void equipment_screen_write(char *text, size_t size) {
  text[0] = '\0';
  size_t length = 0;
  int count = 0;
  for (int i = 0; i < (int)ARRAY_LENGTH(s_equipment); i++) {
    if (prv_is_on(i) && length < size) {
      length += snprintf(text + length, size - length, "%s%s", length > 0 ? ", " : "",
                         s_equipment[i].name);
      count++;
    }
  }
  if (count == ARRAY_LENGTH(s_equipment)) {
    snprintf(text, size, "All");
  } else if (count > 2) {  // more names don't fit
    snprintf(text, size, "%d of %d", count, (int)ARRAY_LENGTH(s_equipment));
  }
}

// ---------------------------------------------------------------------------
// The switches
// ---------------------------------------------------------------------------

#define BOX_SIZE 18
#define BOX_RIGHT PBL_IF_ROUND_ELSE(PBL_DISPLAY_WIDTH >= 200 ? 34 : 14, 12)  // space beside it

static void prv_draw_box(GContext *ctx, const Layer *cell, bool on) {
  const GRect bounds = layer_get_bounds(cell);
  const GRect box = GRect(bounds.size.w - BOX_SIZE - BOX_RIGHT, (bounds.size.h - BOX_SIZE) / 2,
                          BOX_SIZE, BOX_SIZE);
  graphics_context_set_stroke_color(ctx, menu_cell_layer_is_highlighted(cell) ? GColorWhite
                                                                              : GColorBlack);
  graphics_context_set_stroke_width(ctx, 1);
  graphics_draw_rect(ctx, box);
  graphics_draw_rect(ctx, grect_inset(box, GEdgeInsets(1)));
  if (on) {
    const GPoint middle = GPoint(box.origin.x + 8, box.origin.y + 12);
    graphics_context_set_stroke_width(ctx, 3);
    graphics_draw_line(ctx, GPoint(middle.x - 3, middle.y - 3), middle);
    graphics_draw_line(ctx, middle, GPoint(middle.x + 5, middle.y - 6));
  }
}

static uint16_t prv_rows(MenuLayer *menu, uint16_t section, void *context) {
  return ARRAY_LENGTH(s_equipment);
}

static int16_t prv_row_height(MenuLayer *menu, MenuIndex *index, void *context) {
  return list_row_height(menu, index, false);
}

static void prv_draw_header(GContext *ctx, const Layer *cell, uint16_t section, void *context) {
  list_draw_header(ctx, cell, "Equipment");
}

static void prv_draw_row(GContext *ctx, const Layer *cell, MenuIndex *index, void *context) {
  menu_cell_basic_draw(ctx, cell, s_equipment[index->row].name, NULL, NULL);
  prv_draw_box(ctx, cell, prv_is_on(index->row));
}

static void prv_select(MenuLayer *menu, MenuIndex *index, void *context) {
  workouts_set_equipment(workouts_equipment() ^ s_equipment[index->row].bit);
  app_send_settings();
  menu_layer_reload_data(menu);
}

static void prv_load(Window *window) {
  list_load(window, &s_list, (MenuLayerCallbacks) {
    .get_num_rows = prv_rows,
    .get_header_height = list_header_height,
    .get_cell_height = prv_row_height,
    .draw_header = prv_draw_header,
    .draw_row = prv_draw_row,
    .select_click = prv_select,
  }, 0);
}

static void prv_unload(Window *window) {
  list_unload(&s_list);
  window_destroy(window);
}

void equipment_screen_open(void) {
  Window *window = window_create();
  window_set_window_handlers(window, (WindowHandlers) {
    .load = prv_load,
    .unload = prv_unload,
  });
  window_stack_push(window, true);
}

void equipment_screen_refresh(void) {
  if (s_list.menu) {
    menu_layer_reload_data(s_list.menu);
  }
}
