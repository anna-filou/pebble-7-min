// Tests for shared/c/random_workout.c:
// gcc -Wall -I shared/c -o /tmp/random-test test/random-test.c shared/c/random_workout.c && /tmp/random-test

#include <assert.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "exercise_list.h"
#include "random_workout.h"

typedef struct {
  const char *name;
  bool sides;
  int type;
  int equipment;
} Known;

#define AS_KNOWN(id, name, figure, sides, type, equipment) { name, sides, type, equipment },
static const Known s_known[] = { CLASSIC_EXERCISES(AS_KNOWN) MORE_EXERCISES(AS_KNOWN) };
#define KNOWN_COUNT ((int)(sizeof(s_known) / sizeof(s_known[0])))

static bool fits(const Known *known, int equipment) {
  return known->equipment == EQUIPMENT_NONE ? !(equipment & EQUIPMENT_NO_BODYWEIGHT)
                                            : (known->equipment & equipment) != 0;
}

// Whether a type has at least "least" exercises, not counting the ones with two sides
static bool has(int type, int equipment, int least) {
  for (int i = 0; i < KNOWN_COUNT; i++) {
    least -= s_known[i].type == type && !s_known[i].sides && fits(&s_known[i], equipment);
  }
  return least <= 0;
}

static void check(int type, int equipment, int count) {
  RandomStep steps[MAX_RANDOM_STEPS + 1];  // with the spares
  memset(steps, 0xEE, sizeof(steps));
  const int made = random_workout_choose(type, equipment, count, steps);
  assert(made <= MAX_RANDOM_STEPS);
  assert(steps[MAX_RANDOM_STEPS].id == 0xEE);  // nothing past the end
  int halves = 0;
  for (int i = 0; i < made; i++) {
    assert(steps[i].half == (s_known[steps[i].id].sides && s_known[steps[i].id].type != STRETCHING));
    halves += steps[i].half;
  }
  assert(made - halves / 2 == count || made == MAX_RANDOM_STEPS);  // together as long as "count"
  const int end = made;
  count = MAX_RANDOM_STEPS;  // the spares follow the same rules
  assert(end == count || steps[end].side != SIDE_RIGHT);  // the end isn't between two sides

  if (type != FULL_BODY && !has(type, equipment, 2)) {
    equipment &= ~EQUIPMENT_NO_BODYWEIGHT;  // too few others
  }

  int times[KNOWN_COUNT] = { 0 };
  int previous_type = -1;
  for (int i = 0; i < count; i++) {
    const Known *known = &s_known[steps[i].id];
    assert(steps[i].id < KNOWN_COUNT);
    assert(fits(known, equipment));  // nothing that isn't there
    // The type; full body takes turns between four
    assert(type == FULL_BODY ? known->type >= UPPER_BODY && known->type <= CARDIO
                             : known->type == type);
    if (type == FULL_BODY && previous_type >= 0) {
      int next = previous_type;
      do {
        next = next == CARDIO ? UPPER_BODY : next + 1;
      } while (!has(next, equipment, 1));
      assert(known->type == next);
    }
    previous_type = known->type;
    // Never the same one twice in a row
    assert(i == 0 || steps[i - 1].id != steps[i].id);

    // Nothing comes back before all of its type have been used (near the end, the ones with two
    // sides may not fit any more)
    if (i + 3 < end || (i >= end && i + 3 < count)) {
      for (int other = 0; other < KNOWN_COUNT; other++) {
        assert(s_known[other].type != known->type || !fits(&s_known[other], equipment) ||
               times[other] >= times[steps[i].id]);
      }
    }
    times[steps[i].id]++;
    // Both sides, left first
    if (known->sides) {
      assert(steps[i].side == SIDE_LEFT && i + 1 < count);
      i++;
      assert(steps[i].side == SIDE_RIGHT && steps[i].id == steps[i - 1].id);
    } else {
      assert(steps[i].side == SIDE_NONE);
    }
  }
}

int main(void) {
  // 30 s and 5 s rest: 17 exercises take 9:50
  assert(random_workout_count(10, 30, 5) == 17);
  assert(random_workout_count(5, 30, 5) == 9);
  assert(random_workout_count(5, 60, 60) == 3);
  assert(random_workout_count(60, 30, 5) == 103);
  assert(random_workout_count(60, 15, 0) == MAX_RANDOM_STEPS);

  for (int round = 0; round < 3000; round++) {
    for (int type = FULL_BODY; type < TYPE_COUNT; type++) {
      // every combination
      if (round % 32 != EQUIPMENT_NO_BODYWEIGHT) {  // the watch and the phone don't allow it alone
        check(type, round % 32, 1 + rand() % MAX_RANDOM_STEPS);
      }
    }
  }

  const int all_equipment = EQUIPMENT_DUMBBELLS | EQUIPMENT_KETTLEBELL |
                            EQUIPMENT_SHORT_BAND | EQUIPMENT_LONG_BAND;
  assert(random_workout_equipment(FULL_BODY) == all_equipment);
  assert(random_workout_equipment(LOWER_BODY) == all_equipment);
  assert(random_workout_equipment(CARDIO) == EQUIPMENT_NONE);
  assert(random_workout_equipment(STRETCHING) == EQUIPMENT_NONE);

  // Without bodyweight exercises, there is enough for these
  assert(has(UPPER_BODY, EQUIPMENT_DUMBBELLS | EQUIPMENT_NO_BODYWEIGHT, 5));
  assert(has(LOWER_BODY, EQUIPMENT_KETTLEBELL | EQUIPMENT_NO_BODYWEIGHT, 5));
  assert(has(CORE, EQUIPMENT_KETTLEBELL | EQUIPMENT_NO_BODYWEIGHT, 3));
  assert(!has(CARDIO, EQUIPMENT_NO_BODYWEIGHT | all_equipment, 1));

  // One of each, to read
  for (int type = FULL_BODY; type < TYPE_COUNT; type++) {
    RandomStep steps[MAX_RANDOM_STEPS];
    const int count = random_workout_choose(
        type, EQUIPMENT_KETTLEBELL | EQUIPMENT_NO_BODYWEIGHT, 17, steps);
    printf("%s:", random_workout_name(type));
    for (int i = 0; i < count; i++) {
      printf(" %s%s;", s_known[steps[i].id].name, steps[i].side == SIDE_LEFT ? " (L)" :
             steps[i].side == SIDE_RIGHT ? " (R)" : "");
    }
    printf("\n");
  }
  printf("ok\n");
  return 0;
}
