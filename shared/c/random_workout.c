#include "random_workout.h"

#include <stdlib.h>

#include "exercise_list.h"

typedef struct {
  bool sides;
  unsigned char type;
  unsigned char equipment;
} Choice;

#define AS_CHOICE(id, name, figure, sides, type, equipment) { sides, type, equipment },
static const Choice s_choices[] = { CLASSIC_EXERCISES(AS_CHOICE) MORE_EXERCISES(AS_CHOICE) };
#define CHOICE_COUNT ((int)(sizeof(s_choices) / sizeof(s_choices[0])))

// Steps between two times of the same exercise, if there are enough others.
#define WISHED_GAP 6

const char *random_workout_name(WorkoutType type) {
  static const char *const names[TYPE_COUNT] = {
    "Full body", "Upper body", "Lower body", "Core", "Cardio", "Stretching"
  };
  return names[type];
}

int random_workout_count(int minutes, int exercise_seconds, int rest_seconds) {
  const int each = exercise_seconds + rest_seconds;
  const int count = (60 * minutes + rest_seconds + each / 2) / each;  // no rest after the last one
  return count > MAX_RANDOM_STEPS ? MAX_RANDOM_STEPS : count;
}

int random_workout_equipment(WorkoutType type) {
  int equipment = EQUIPMENT_NONE;
  for (int i = 0; i < CHOICE_COUNT; i++) {
    if (type == FULL_BODY ? s_choices[i].type <= CARDIO : s_choices[i].type == type) {
      equipment |= s_choices[i].equipment;
    }
  }
  return equipment;
}

static bool prv_fits(int i, int equipment) {
  return s_choices[i].equipment == EQUIPMENT_NONE ? !(equipment & EQUIPMENT_NO_BODYWEIGHT)
                                                  : (s_choices[i].equipment & equipment) != 0;
}

// How many exercises of a type fit, without the ones with two sides: at the end of a workout,
// there may be no room for those.
static int prv_count_fitting(WorkoutType type, int equipment) {
  int count = 0;
  for (int i = 0; i < CHOICE_COUNT; i++) {
    count += s_choices[i].type == type && !s_choices[i].sides && prv_fits(i, equipment);
  }
  return count;
}

int random_workout_choose(WorkoutType type, int equipment, int count, RandomStep *steps) {
  unsigned char times[CHOICE_COUNT];  // how often each has been used
  int last[CHOICE_COUNT];             // the step where it was used last
  for (int i = 0; i < CHOICE_COUNT; i++) {
    times[i] = 0;
    last[i] = -WISHED_GAP;
  }

  if (type != FULL_BODY && prv_count_fitting(type, equipment) < 2) {
    equipment &= ~EQUIPMENT_NO_BODYWEIGHT;
  }

  int turn = rand() % 4;
  int at = 0;
  int used = 0;  // the time, in exercises
  int steps_for_count = 0;
  while (at < MAX_RANDOM_STEPS) {
    int now = type;
    if (type == FULL_BODY) {
      do {
        now = UPPER_BODY + turn++ % 4;
      } while (prv_count_fitting(now, equipment) == 0);
    }
    const int for_sides = now == STRETCHING ? 2 : 1;  // a stretch takes the full time on each side
    // At the end of the workout and of all steps, there may be no room for both sides.
    const int room = used < count ? count - used : for_sides;
    #define POSSIBLE(i) (s_choices[i].type == now && prv_fits(i, equipment) && \
                         (!s_choices[i].sides || (at + 2 <= MAX_RANDOM_STEPS && for_sides <= room)))

    int fewest = 255;
    for (int i = 0; i < CHOICE_COUNT; i++) {
      if (POSSIBLE(i) && times[i] < fewest) {
        fewest = times[i];
      }
    }
    int chosen = 0;
    for (int gap = WISHED_GAP, found = 0; found == 0; gap--) {
      for (int i = 0; i < CHOICE_COUNT; i++) {
        // Each one that is found has the same chance to be the chosen one in the end.
        if (POSSIBLE(i) && times[i] == fewest && at - last[i] >= gap && rand() % ++found == 0) {
          chosen = i;
        }
      }
    }
    #undef POSSIBLE

    const bool sides = s_choices[chosen].sides;
    const bool half = sides && for_sides == 1;
    steps[at++] = (RandomStep) { chosen, sides ? SIDE_LEFT : SIDE_NONE, half };
    if (sides) {
      steps[at++] = (RandomStep) { chosen, SIDE_RIGHT, half };
    }
    used += sides ? for_sides : 1;
    times[chosen]++;
    last[chosen] = at - 1;
    if (used <= count) {
      steps_for_count = at;
    }
  }
  return steps_for_count;
}
