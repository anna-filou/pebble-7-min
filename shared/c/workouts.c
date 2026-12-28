#include "workouts.h"

#include "app_config.h"
#include "exercise_list.h"

// ---------------------------------------------------------------------------
// The exercises
// ---------------------------------------------------------------------------

#if ALL_WORKOUTS
#define EXERCISES(X) CLASSIC_EXERCISES(X) MORE_EXERCISES(X)
#else
#define EXERCISES(X) CLASSIC_EXERCISES(X)
#endif

#define AS_ID(id, name, figure, sides, type, equipment) id,
enum { EXERCISES(AS_ID) KNOWN_COUNT };

typedef struct {
  const char *name;
  uint32_t figure;             // 0: not drawn yet, so only the name is shown
} Known;

#define AS_KNOWN(id, name, figure, sides, type, equipment) { name, figure },
static const Known s_known[] = { EXERCISES(AS_KNOWN) };

// ---------------------------------------------------------------------------
// The built-in workouts
// ---------------------------------------------------------------------------

typedef struct {
  uint8_t id;
  uint8_t side;
  uint8_t seconds;
} Step;

static const Step s_classic[] = {
  { JUMPING_JACKS, SIDE_NONE, 30 },
  { WALL_SIT, SIDE_NONE, 30 },
  { PUSH_UPS, SIDE_NONE, 30 },
  { CRUNCHES, SIDE_NONE, 30 },
  { STEP_UPS, SIDE_NONE, 30 },
  { SQUATS, SIDE_NONE, 30 },
  { TRICEPS_DIPS, SIDE_NONE, 30 },
  { PLANK, SIDE_NONE, 30 },
  { HIGH_KNEES, SIDE_NONE, 30 },
  { LUNGES, SIDE_NONE, 30 },
  { PUSH_UP_AND_ROTATION, SIDE_NONE, 30 },
  { SIDE_PLANK, SIDE_LEFT, 15 },   // one exercise, with a rest to turn over
  { SIDE_PLANK, SIDE_RIGHT, 15 },
};

#if ALL_WORKOUTS
// The New York Times' advanced workout, with two dumbbells.
static const Step s_advanced[] = {
  { REVERSE_LUNGE_AND_TWIST, SIDE_NONE, 30 },
  { SIDE_PLANK, SIDE_LEFT, 30 },
  { PUSH_UP_ROW_BURPEE, SIDE_NONE, 60 },
  { SIDE_PLANK, SIDE_RIGHT, 30 },
  { DEADLIFT_CURL_PRESS, SIDE_LEFT, 60 },
  { DEADLIFT_CURL_PRESS, SIDE_RIGHT, 60 },
  { PLANK_WITH_ARM_LIFT, SIDE_NONE, 30 },
  { SIDE_LUNGE_PRESS, SIDE_NONE, 60 },
  { BENT_OVER_ROW, SIDE_NONE, 60 },
};
#endif

typedef struct {
  const char *name;
  const char *summary;         // without minutes: they depend on the settings
  const Step *steps;
  uint8_t count;
} BuiltIn;

// Shorter on the narrow screens, where the list would cut it off.
#define ADVANCED_NAME (PBL_DISPLAY_WIDTH >= 200 ? "7-Minute Advanced" : "7-Min Advanced")

// The first one is WORKOUT_7_MINUTE.
static const BuiltIn s_built_in[] = {
  { "7-Minute Workout", "12 exercises", s_classic, ARRAY_LENGTH(s_classic) },
#if ALL_WORKOUTS
  { ADVANCED_NAME, "With dumbbells", s_advanced, ARRAY_LENGTH(s_advanced) },
#endif
};
#define BUILT_IN_COUNT ((int)ARRAY_LENGTH(s_built_in))

// ---------------------------------------------------------------------------
// The owner's workouts
// ---------------------------------------------------------------------------

// They are kept exactly as the phone sends them (packWorkouts in shared/js/custom.js), one
// workout after the other:
//   its name, 0, the number of exercises, and for each exercise:
//     its place in the exercise list (NO_FIGURE if it isn't there), its side,
//     its seconds (2 bytes, the low one first), its name, 0 (empty if it is in the list)
#define NO_FIGURE 255
#define MAX_CUSTOM_BYTES 3000  // the same limit as in shared/js/custom.js

#define KEY_REST 1
#define KEY_CUSTOM_SIZE 3        // 2 was a setting of version 0.1
#define KEY_CLOCK 4
#define KEY_MOVE_PAUSED 5
#define KEY_BAR 6
#define KEY_SECONDS 7
#define KEY_PROGRESS 8
#define KEY_COLOR 9
#define KEY_DURATION 10
#define KEY_RANDOM_MINUTES 11
#define KEY_UNSENT 12
#define KEY_LONG_REST 13
#define KEY_LONG_REST_EVERY 14
#define KEY_EQUIPMENT 15
#define KEY_CUSTOM 100         // and the next ones: PERSIST_DATA_MAX_LENGTH bytes in each

#define DEFAULT_REST 5
#define DEFAULT_DURATION 30
#define DEFAULT_LONG_REST 30
#define DEFAULT_LONG_REST_EVERY 5
#define DEFAULT_RANDOM_MINUTES 10

// When the clock is shown. The numbers are the same in config.js.
#define CLOCK_NEVER 0
#define CLOCK_ALWAYS 1
#define CLOCK_PAUSED 2

static Durations s_durations = {
  DEFAULT_DURATION, DEFAULT_REST, DEFAULT_LONG_REST, DEFAULT_LONG_REST_EVERY
};
static int s_clock = CLOCK_ALWAYS;
static int s_move_paused = 0;
static int s_bar = 0;
static int s_seconds = 0;
static int s_progress = 0;
static int s_color = 0x000000;
static uint8_t *s_custom;
static int s_custom_size;

// Reads the stored bytes from start to end. Past the end, everything is 0.
typedef struct {
  int at;
} Reader;

static uint8_t prv_read_byte(Reader *reader) {
  return reader->at < s_custom_size ? s_custom[reader->at++] : 0;
}

static void prv_read_name(Reader *reader, char *name) {
  int length = 0;
  char c;
  while ((c = prv_read_byte(reader)) != 0) {
    if (length < NAME_BYTES - 1) {
      name[length++] = c;
    }
  }
  name[length] = 0;
}

static void prv_set_known(Exercise *exercise, int id, Side side) {
  exercise->skipped = false;
  exercise->name = s_known[id].name;
  exercise->figure = s_known[id].figure;
  exercise->side = side;
}

// "own_name" gets the name that is stored with it, and must live as long as the exercise.
static void prv_read_exercise(Reader *reader, Exercise *exercise, char *own_name) {
  const int id = prv_read_byte(reader);
  const Side side = prv_read_byte(reader);
  const int low = prv_read_byte(reader);
  exercise->seconds = low + 256 * prv_read_byte(reader);
  if (exercise->seconds == 0) {
    exercise->seconds = 1;
  }
  prv_read_name(reader, own_name);
  exercise->skipped = false;
  exercise->name = own_name;
  exercise->figure = 0;
  exercise->side = SIDE_NONE;
  if (id < KNOWN_COUNT) {
    prv_set_known(exercise, id, side);
  }
}

// Goes to the start of a workout of the owner's: the first is number 0.
static Reader prv_find_custom(int number) {
  Reader reader = { 0 };
  char name[NAME_BYTES];
  Exercise exercise;
  while (number-- > 0) {
    prv_read_name(&reader, name);
    for (int left = prv_read_byte(&reader); left > 0; left--) {
      prv_read_exercise(&reader, &exercise, name);
    }
  }
  return reader;
}

static int prv_custom_count(void) {
  int count = 0;
  while (prv_find_custom(count).at < s_custom_size) {
    count++;
  }
  return count;
}

// ---------------------------------------------------------------------------
// Rests
// ---------------------------------------------------------------------------

Durations workouts_durations(void) {
  return s_durations;
}

bool workouts_rest_is_long(const Exercise *exercise) {
  return exercise->long_rest && s_durations.long_rest > s_durations.rest;
}

int workouts_rest_before(const Exercise *exercise) {
  return workouts_rest_is_long(exercise) ? s_durations.long_rest : s_durations.rest;
}

bool workouts_is_other_side(const Exercise *exercise, const Exercise *before) {
  return before->side == SIDE_LEFT && exercise->side == SIDE_RIGHT &&
         exercise->name == before->name;
}

// Marks the exercises that come after a long rest. Call it for each exercise of a workout, in
// order, with the one before it (NULL for the first). "done" counts between the calls.
static void prv_mark_long_rest(Exercise *exercise, const Exercise *before, int *done) {
  exercise->long_rest = false;
  if (!before) {
    *done = 0;
    return;
  }
  // Two sides are one exercise, without a long rest between them.
  if (workouts_is_other_side(exercise, before)) {
    return;
  }
  *done += before->skipped ? 0 : 1;
  if (*done >= s_durations.long_rest_every) {
    exercise->long_rest = true;
    *done = 0;
  }
}

void workouts_mark_long_rests(Exercise *exercises, int count) {
  int done;
  for (int i = 0; i < count; i++) {
    prv_mark_long_rest(&exercises[i], i > 0 ? &exercises[i - 1] : NULL, &done);
  }
}

void workouts_avoid_sides(Exercise *exercises, int at, int count) {
  if (exercises[at].side != SIDE_LEFT) {
    return;
  }
  for (int i = at + 2; i + 1 < count; i++) {
    // Never the same one twice in a row, neither here nor where it is taken away.
    if (exercises[i].side == SIDE_NONE && exercises[i - 1].name != exercises[i + 1].name &&
        (at == 0 || exercises[i].name != exercises[at - 1].name)) {
      const Exercise found = exercises[i];
      memmove(&exercises[at + 1], &exercises[at], (i - at) * sizeof(Exercise));
      exercises[at] = found;
      workouts_mark_long_rests(exercises, count);
      return;
    }
  }
}

// ---------------------------------------------------------------------------
// Reading workouts
// ---------------------------------------------------------------------------

int workouts_count(void) {
  return BUILT_IN_COUNT + prv_custom_count();
}

#if ALL_WORKOUTS
static WorkoutType s_random_type;
static int s_random_minutes;
static int s_equipment = EQUIPMENT_NONE;

void workouts_set_random(WorkoutType type, int minutes) {
  s_random_type = type;
  s_random_minutes = minutes;
  persist_write_int(KEY_RANDOM_MINUTES, minutes);
}

int workouts_random_minutes(void) {
  return persist_exists(KEY_RANDOM_MINUTES) ? persist_read_int(KEY_RANDOM_MINUTES)
                                            : DEFAULT_RANDOM_MINUTES;
}

static int prv_choose_exercises(Exercise *exercises) {
  static RandomStep steps[MAX_RANDOM_STEPS];  // too large for the stack
  random_workout_choose(s_random_type, s_equipment, steps);
  for (int i = 0; i < MAX_RANDOM_STEPS; i++) {
    prv_set_known(&exercises[i], steps[i].id, steps[i].side);
    exercises[i].seconds = s_durations.exercise / (steps[i].half ? 2 : 1);
  }
  workouts_mark_long_rests(exercises, MAX_RANDOM_STEPS);
  // It ends with the exercise that makes the minutes full.
  int seconds = 0;
  for (int i = 0; i < MAX_RANDOM_STEPS; i++) {
    seconds += i > 0 ? workouts_rest_before(&exercises[i]) : 0;
    if (seconds + exercises[i].seconds >= 60 * s_random_minutes) {
      workouts_avoid_sides(exercises, i, MAX_RANDOM_STEPS);
    }
    seconds += exercises[i].seconds;
    if (seconds >= 60 * s_random_minutes && exercises[i].side != SIDE_LEFT) {
      return i + 1;
    }
  }
  return MAX_RANDOM_STEPS;
}

bool workouts_can_have_long_rests(int workout) {
  return workout == WORKOUT_RANDOM || workout >= BUILT_IN_COUNT;
}

static bool s_unsent;          // something was set here, and the phone doesn't have it yet

static void prv_set_unsent(void) {
  s_unsent = true;
  persist_write_bool(KEY_UNSENT, true);
}

int workouts_equipment(void) {
  return s_equipment;
}

void workouts_set_equipment(int equipment) {
  // With nothing else, there are only the bodyweight exercises.
  s_equipment = equipment == EQUIPMENT_NO_BODYWEIGHT ? EQUIPMENT_NONE : equipment;
  persist_write_int(KEY_EQUIPMENT, s_equipment);
  prv_set_unsent();
}

int workouts_possible_equipment(int workout) {
  return workout == WORKOUT_RANDOM ? random_workout_equipment(s_random_type) : EQUIPMENT_NONE;
}

void workouts_set_durations(Durations durations) {
  s_durations = durations;
  persist_write_int(KEY_DURATION, durations.exercise);
  persist_write_int(KEY_REST, durations.rest);
  persist_write_int(KEY_LONG_REST, durations.long_rest);
  persist_write_int(KEY_LONG_REST_EVERY, durations.long_rest_every);
  prv_set_unsent();
}

bool workouts_unsent(void) {
  return s_unsent;
}
#endif

static int s_stretch_to = 1;
static int s_stretch_from = 1;

void workouts_stretch(int to, int from) {
  s_stretch_to = to;
  s_stretch_from = from;
}

int workouts_minutes(const WorkoutInfo *info, int to, int from) {
  int seconds = info->seconds * to / from + s_durations.rest * (info->count - 1);
  if (s_durations.long_rest > s_durations.rest) {
    seconds += (s_durations.long_rest - s_durations.rest) * info->long_rests;
  }
  return seconds < 60 ? 1 : (seconds + 30) / 60;
}

void workouts_write_name(const Exercise *exercise, char *name) {
  snprintf(name, NAME_BYTES, "%s%s", exercise->name,
           exercise->side == SIDE_LEFT ? ", left" : exercise->side == SIDE_RIGHT ? ", right" : "");
}

static int prv_get_exercises(int workout, Exercise *exercises) {
#if ALL_WORKOUTS
  if (workout == WORKOUT_RANDOM) {
    return prv_choose_exercises(exercises);
  }
#endif
  if (workout < BUILT_IN_COUNT) {
    const BuiltIn *built_in = &s_built_in[workout];
    for (int i = 0; i < built_in->count; i++) {
      prv_set_known(&exercises[i], built_in->steps[i].id, built_in->steps[i].side);
      // The steps are written for exercises of 30 seconds. Some take twice as long, or half.
      exercises[i].seconds = built_in->steps[i].seconds * s_durations.exercise / DEFAULT_DURATION;
      exercises[i].long_rest = false;
    }
    return built_in->count;
  }
  static char s_own_names[MAX_CUSTOM_EXERCISES][NAME_BYTES];
  Reader reader = prv_find_custom(workout - BUILT_IN_COUNT);
  char name[NAME_BYTES];
  prv_read_name(&reader, name);
  int count = prv_read_byte(&reader);
  count = count > MAX_CUSTOM_EXERCISES ? MAX_CUSTOM_EXERCISES : count;
  for (int i = 0; i < count; i++) {
    prv_read_exercise(&reader, &exercises[i], s_own_names[i]);
    exercises[i].seconds = exercises[i].seconds * s_stretch_to / s_stretch_from;
  }
  workouts_mark_long_rests(exercises, count);
  return count;
}

int workouts_get_exercises(int workout, Exercise *exercises, int *with_spares) {
  const int count = prv_get_exercises(workout, exercises);
  *with_spares = ALL_WORKOUTS && workout == WORKOUT_RANDOM ? MAX_EXERCISES : count;
  return count;
}

void workouts_get_info(int workout, WorkoutInfo *info) {
  info->count = info->seconds = info->each = info->long_rests = 0;
#if ALL_WORKOUTS
  if (workout == WORKOUT_RANDOM) {
    snprintf(info->name, NAME_BYTES, "%s, %d min", random_workout_name(s_random_type),
             s_random_minutes);
    info->summary[0] = 0;
    return;
  }
#endif
  if (workout < BUILT_IN_COUNT) {
    const BuiltIn *built_in = &s_built_in[workout];
    snprintf(info->name, NAME_BYTES, "%s", built_in->name);
    snprintf(info->summary, NAME_BYTES, "%s", built_in->summary);
  } else {
    Reader reader = prv_find_custom(workout - BUILT_IN_COUNT);
    Exercise exercise;
    Exercise before;
    int done;
    char name[NAME_BYTES];
    prv_read_name(&reader, info->name);
    info->count = prv_read_byte(&reader);
    for (int i = 0; i < info->count; i++) {
      prv_read_exercise(&reader, &exercise, name);
      info->seconds += exercise.seconds;
      if (i == 0) {
        info->each = exercise.seconds;
      } else if (info->each != exercise.seconds) {
        info->each = 0;
      }
      prv_mark_long_rest(&exercise, i > 0 ? &before : NULL, &done);
      info->long_rests += exercise.long_rest;
      before = exercise;
    }
    snprintf(info->summary, NAME_BYTES, "%d exercise%s, %d min", info->count,
             info->count == 1 ? "" : "s", workouts_minutes(info, 1, 1));
  }
}

bool workouts_show_clock(bool paused) {
  return s_clock == CLOCK_PAUSED ? paused : s_clock != CLOCK_NEVER;
}

bool workouts_show_bar(void) {
  return s_bar != 0;
}

bool workouts_show_progress(void) {
  return s_progress != 0;
}

GColor workouts_color(void) {
  return GColorFromHEX(s_color);
}

bool workouts_show_seconds(void) {
  return s_seconds != 0;
}

bool workouts_move_paused(void) {
  return s_move_paused != 0;
}

// ---------------------------------------------------------------------------
// Storage and messages
// ---------------------------------------------------------------------------

static bool prv_set_custom(const uint8_t *data, int size) {
  uint8_t *copy = NULL;
  if (size > 0) {
    copy = malloc(size);
    if (!copy) {
      return false;
    }
    memcpy(copy, data, size);
  }
  free(s_custom);
  s_custom = copy;
  s_custom_size = size;
  return true;
}

static void prv_store_custom(void) {
  // The size last: if a write fails, the watch starts without them next time, and the
  // phone sends them again.
  persist_write_int(KEY_CUSTOM_SIZE, 0);
  for (int at = 0; at < s_custom_size; at += PERSIST_DATA_MAX_LENGTH) {
    const int left = s_custom_size - at;
    const int size = left < PERSIST_DATA_MAX_LENGTH ? left : PERSIST_DATA_MAX_LENGTH;
    if (persist_write_data(KEY_CUSTOM + at / PERSIST_DATA_MAX_LENGTH, s_custom + at, size) != size) {
      APP_LOG(APP_LOG_LEVEL_ERROR, "Could not store the workouts");
      return;
    }
  }
  persist_write_int(KEY_CUSTOM_SIZE, s_custom_size);
}

void workouts_init(void) {
  if (persist_exists(KEY_REST)) {
    s_durations.rest = persist_read_int(KEY_REST);
  }
  if (persist_exists(KEY_DURATION)) {
    s_durations.exercise = persist_read_int(KEY_DURATION);
  }
  if (persist_exists(KEY_CLOCK)) {
    s_clock = persist_read_int(KEY_CLOCK);
  }
  if (persist_exists(KEY_MOVE_PAUSED)) {
    s_move_paused = persist_read_int(KEY_MOVE_PAUSED);
  }
#if ALL_WORKOUTS
  s_unsent = persist_read_bool(KEY_UNSENT);
  s_equipment = persist_read_int(KEY_EQUIPMENT);  // 0 if it was never set
  if (persist_exists(KEY_LONG_REST) && persist_exists(KEY_LONG_REST_EVERY)) {
    s_durations.long_rest = persist_read_int(KEY_LONG_REST);
    s_durations.long_rest_every = persist_read_int(KEY_LONG_REST_EVERY);
  }
#endif
  s_bar = persist_read_int(KEY_BAR);          // 0 if it was never set
  s_seconds = persist_read_int(KEY_SECONDS);
  s_progress = persist_read_int(KEY_PROGRESS);
  s_color = persist_read_int(KEY_COLOR);
  const int size = persist_read_int(KEY_CUSTOM_SIZE);
  if (size <= 0 || size > MAX_CUSTOM_BYTES) {
    return;
  }
  s_custom = malloc(size);
  if (!s_custom) {
    return;
  }
  for (int at = 0; at < size; at += PERSIST_DATA_MAX_LENGTH) {
    const int left = size - at;
    persist_read_data(KEY_CUSTOM + at / PERSIST_DATA_MAX_LENGTH, s_custom + at,
                      left < PERSIST_DATA_MAX_LENGTH ? left : PERSIST_DATA_MAX_LENGTH);
  }
  s_custom_size = size;
}

void workouts_deinit(void) {
  free(s_custom);
  s_custom = NULL;
  s_custom_size = 0;
}

static bool prv_receive_number(DictionaryIterator *message, uint32_t message_key, int *value,
                                uint32_t storage_key) {
  const Tuple *tuple = dict_find(message, message_key);
  if (!tuple || tuple->value->int32 < 0 || tuple->value->int32 > 0xFFFFFF ||
      tuple->value->int32 == *value) {
    return false;
  }
  *value = tuple->value->int32;
  persist_write_int(storage_key, *value);
  return true;
}

#if ALL_WORKOUTS
static bool prv_is_in(DictionaryIterator *message, uint32_t message_key, int value) {
  const Tuple *tuple = dict_find(message, message_key);
  return tuple && tuple->value->int32 == value;
}
#endif

// The settings that can be changed on the watch too.
static bool prv_receive_shared(DictionaryIterator *message) {
#if ALL_WORKOUTS
  if (s_unsent) {
    if (prv_is_in(message, MESSAGE_KEY_DURATION, s_durations.exercise) &&
        prv_is_in(message, MESSAGE_KEY_REST, s_durations.rest) &&
        prv_is_in(message, MESSAGE_KEY_LONG_REST, s_durations.long_rest) &&
        prv_is_in(message, MESSAGE_KEY_LONG_REST_EVERY, s_durations.long_rest_every) &&
        prv_is_in(message, MESSAGE_KEY_EQUIPMENT, s_equipment)) {
      s_unsent = false;  // the phone has them now
      persist_write_bool(KEY_UNSENT, false);
    }
    return false;
  }
#endif
  bool changed = prv_receive_number(message, MESSAGE_KEY_REST, &s_durations.rest, KEY_REST);
  changed |= prv_receive_number(message, MESSAGE_KEY_DURATION, &s_durations.exercise, KEY_DURATION);
#if ALL_WORKOUTS
  changed |= prv_receive_number(message, MESSAGE_KEY_LONG_REST, &s_durations.long_rest,
                                KEY_LONG_REST);
  changed |= prv_receive_number(message, MESSAGE_KEY_LONG_REST_EVERY,
                                &s_durations.long_rest_every, KEY_LONG_REST_EVERY);
  changed |= prv_receive_number(message, MESSAGE_KEY_EQUIPMENT, &s_equipment, KEY_EQUIPMENT);
#endif
  return changed;
}

bool workouts_receive(DictionaryIterator *message) {
  bool changed = prv_receive_shared(message);
  changed |= prv_receive_number(message, MESSAGE_KEY_CLOCK, &s_clock, KEY_CLOCK);
  changed |= prv_receive_number(message, MESSAGE_KEY_MOVE_PAUSED, &s_move_paused, KEY_MOVE_PAUSED);
  changed |= prv_receive_number(message, MESSAGE_KEY_BAR, &s_bar, KEY_BAR);
  changed |= prv_receive_number(message, MESSAGE_KEY_SECONDS, &s_seconds, KEY_SECONDS);
  changed |= prv_receive_number(message, MESSAGE_KEY_PROGRESS, &s_progress, KEY_PROGRESS);
  changed |= prv_receive_number(message, MESSAGE_KEY_COLOR, &s_color, KEY_COLOR);
  const Tuple *custom = dict_find(message, MESSAGE_KEY_WORKOUTS);
  // The first byte is only there because an empty list can't be sent.
  if (custom && custom->type == TUPLE_BYTE_ARRAY && custom->length >= 1 &&
      custom->length - 1 <= MAX_CUSTOM_BYTES) {
    const uint8_t *data = custom->value->data + 1;
    const int size = custom->length - 1;
    if (size != s_custom_size || (size > 0 && memcmp(data, s_custom, size) != 0)) {
      if (prv_set_custom(data, size)) {
        prv_store_custom();
        changed = true;
      }
    }
  }
  return changed;
}
