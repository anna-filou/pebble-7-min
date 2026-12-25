#include "list.h"

#include "clock_strip.h"

// ---------------------------------------------------------------------------
// The clock strip
// ---------------------------------------------------------------------------

static void prv_draw_strip(Layer *layer, GContext *ctx) {
  const GRect bounds = layer_get_bounds(layer);
  graphics_context_set_fill_color(ctx, GColorWhite);
  graphics_fill_rect(ctx, bounds, 0, GCornerNone);
  // Lower on round screens, where the screen is wider.
  const int down = PBL_IF_ROUND_ELSE(2, 0);
  clock_strip_draw(ctx, GRect(0, down, bounds.size.w, bounds.size.h - down), GColorBlack, NULL);

  // A thin line along the bottom, so the strip stands apart from what is under it.
  graphics_context_set_fill_color(ctx, GColorBlack);
  graphics_fill_rect(ctx, GRect(0, bounds.size.h - 1, bounds.size.w, 1), 0, GCornerNone);
}

// ---------------------------------------------------------------------------
// A list
// ---------------------------------------------------------------------------

#define LARGE (PBL_DISPLAY_WIDTH >= 200)
#define HEADER_FONT (LARGE ? FONT_KEY_GOTHIC_18 : FONT_KEY_GOTHIC_14)
#define HEADER_HEIGHT (LARGE ? 28 : 22)
#define HEADER_LEFT PBL_IF_ROUND_ELSE(0, LARGE ? 10 : 5)  // in line with the rows' text
#define ROW_HEIGHT (LARGE ? 40 : 36)
#define ROW_HEIGHT_SUMMARY (LARGE ? 56 : 44)
// On round screens, the selected row is in the middle and higher.
#define ROW_HEIGHT_ROUND 36
#define ROW_HEIGHT_ROUND_SELECTED 60

int16_t list_header_height(MenuLayer *menu, uint16_t section, void *context) {
  return HEADER_HEIGHT;
}

void list_draw_header(GContext *ctx, const Layer *cell, const char *text) {
  const GRect bounds = layer_get_bounds(cell);
  graphics_context_set_text_color(ctx, GColorBlack);
  graphics_draw_text(ctx, text, fonts_get_system_font(HEADER_FONT),
                     GRect(HEADER_LEFT, 1, bounds.size.w - HEADER_LEFT, bounds.size.h),
                     GTextOverflowModeTrailingEllipsis,
                     PBL_IF_ROUND_ELSE(GTextAlignmentCenter, GTextAlignmentLeft), NULL);
}

int16_t list_row_height(MenuLayer *menu, MenuIndex *index, bool summary) {
  return PBL_IF_ROUND_ELSE(
      menu_layer_is_index_selected(menu, index) ? ROW_HEIGHT_ROUND_SELECTED : ROW_HEIGHT_ROUND,
      summary ? ROW_HEIGHT_SUMMARY : ROW_HEIGHT);
}

void list_load(Window *window, List *list, MenuLayerCallbacks callbacks, int selected_row) {
  Layer *root = window_get_root_layer(window);
  const GRect bounds = layer_get_bounds(root);

  list->menu = menu_layer_create(GRect(0, CLOCK_STRIP_HEIGHT, bounds.size.w,
                                       bounds.size.h - CLOCK_STRIP_HEIGHT));
  menu_layer_set_callbacks(list->menu, NULL, callbacks);
  menu_layer_set_highlight_colors(list->menu, GColorBlack, GColorWhite);
  menu_layer_set_click_config_onto_window(list->menu, window);
  menu_layer_set_selected_index(list->menu, MenuIndex(0, selected_row), MenuRowAlignCenter, false);
  layer_add_child(root, menu_layer_get_layer(list->menu));

  list->strip = layer_create(GRect(0, 0, bounds.size.w, CLOCK_STRIP_HEIGHT));
  layer_set_update_proc(list->strip, prv_draw_strip);
  layer_add_child(root, list->strip);
}

void list_unload(List *list) {
  menu_layer_destroy(list->menu);
  list->menu = NULL;
  layer_destroy(list->strip);
}
