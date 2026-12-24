#include "clock_strip.h"

// In both large fonts, digits and capitals are 14 pixels tall and start 10 pixels below the top
// of their text box. In both small ones, they are 11 pixels tall and start 7 pixels down.
#define TIME_FONT (CLOCK_STRIP_LARGE ? FONT_KEY_GOTHIC_24_BOLD : FONT_KEY_GOTHIC_18_BOLD)
#define DATE_FONT (CLOCK_STRIP_LARGE ? FONT_KEY_GOTHIC_24 : FONT_KEY_GOTHIC_18)
#define TEXT_BOX_HEIGHT 30
#define DIGIT_HEIGHT (CLOCK_STRIP_LARGE ? 14 : 11)
#define DIGIT_TOP (CLOCK_STRIP_LARGE ? 10 : 7)
#define SIDE_SPACE (PBL_DISPLAY_WIDTH >= 200 ? 10 : 5)  // level with the names in the list
#define TIME_DATE_GAP 6        // space between the time and the date's slash

static int prv_text_width(const char *text, GFont font) {
  return graphics_text_layout_get_content_size(text, font,
                                               GRect(0, 0, PBL_DISPLAY_WIDTH, TEXT_BOX_HEIGHT),
                                               GTextOverflowModeTrailingEllipsis,
                                               GTextAlignmentLeft).w;
}

static void prv_draw_text(GContext *ctx, const char *text, GFont font, int x, int y, int width) {
  graphics_draw_text(ctx, text, font, GRect(x, y, width + 4, TEXT_BOX_HEIGHT),
                     GTextOverflowModeTrailingEllipsis, GTextAlignmentLeft, NULL);
}

void clock_strip_draw(GContext *ctx, GRect box, GColor text_color, const char *right) {
  char time_text[12];
  clock_copy_time_string(time_text, sizeof(time_text));
  const GFont time_font = fonts_get_system_font(TIME_FONT);
  const int time_width = prv_text_width(time_text, time_font);
  const int y = box.origin.y + (box.size.h - DIGIT_HEIGHT) / 2 - DIGIT_TOP;
  graphics_context_set_text_color(ctx, text_color);

#if defined(PBL_ROUND)
  prv_draw_text(ctx, time_text, time_font, box.origin.x + (box.size.w - time_width) / 2, y,
                time_width);
#else
  const GFont date_font = fonts_get_system_font(DATE_FONT);
  if (right) {
    const int right_width = prv_text_width(right, date_font);
    prv_draw_text(ctx, time_text, time_font, box.origin.x + SIDE_SPACE, y, time_width);
    prv_draw_text(ctx, right, date_font, box.origin.x + box.size.w - SIDE_SPACE - right_width, y,
                  right_width);
    return;
  }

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
  const int date_width = prv_text_width(date_text, date_font);

  // The date only where it fits.
  const int both = time_width + TIME_DATE_GAP + date_width;
  const bool with_date = both <= box.size.w;
  const int x = box.origin.x + (box.size.w - (with_date ? both : time_width)) / 2;
  prv_draw_text(ctx, time_text, time_font, x, y, time_width);
  if (with_date) {
    prv_draw_text(ctx, date_text, date_font, x + time_width + TIME_DATE_GAP, y, date_width);
  }
#endif
}
