// Made by tools/export-figures.py. Change the exercises there, not here.
#pragma once

// X(id, name, figure, has a left and a right side)
#define CLASSIC_EXERCISES(X) \
  X(JUMPING_JACKS, "Jumping jacks", RESOURCE_ID_FIGURE_JUMPING_JACKS, false) \
  X(WALL_SIT, "Wall sit", RESOURCE_ID_FIGURE_WALL_SIT, false) \
  X(PUSH_UPS, "Push-ups", RESOURCE_ID_FIGURE_PUSH_UPS, false) \
  X(CRUNCHES, "Crunches", RESOURCE_ID_FIGURE_CRUNCHES, false) \
  X(STEP_UPS, "Step-ups", RESOURCE_ID_FIGURE_STEP_UPS, false) \
  X(SQUATS, "Squats", RESOURCE_ID_FIGURE_SQUATS, false) \
  X(TRICEPS_DIPS, "Triceps dips", RESOURCE_ID_FIGURE_TRICEPS_DIPS, false) \
  X(PLANK, "Plank", RESOURCE_ID_FIGURE_PLANK, false) \
  X(HIGH_KNEES, "High knees", RESOURCE_ID_FIGURE_HIGH_KNEES, false) \
  X(LUNGES, "Lunges", RESOURCE_ID_FIGURE_LUNGES, false) \
  X(PUSH_UP_AND_ROTATION, "Push-up and rotation", RESOURCE_ID_FIGURE_PUSH_UP_AND_ROTATION, false) \
  X(SIDE_PLANK, "Side plank", RESOURCE_ID_FIGURE_SIDE_PLANK, true)

#define MORE_EXERCISES(X) \
  X(REVERSE_LUNGE_AND_TWIST, "Reverse lunge and twist", RESOURCE_ID_FIGURE_REVERSE_LUNGE_AND_TWIST, false) \
  X(PUSH_UP_ROW_BURPEE, "Push-up, row, burpee", RESOURCE_ID_FIGURE_PUSH_UP_ROW_BURPEE, false) \
  X(DEADLIFT_CURL_PRESS, "Deadlift, curl, press", RESOURCE_ID_FIGURE_DEADLIFT_CURL_PRESS, true) \
  X(PLANK_WITH_ARM_LIFT, "Plank with arm lift", RESOURCE_ID_FIGURE_PLANK_WITH_ARM_LIFT, false) \
  X(SIDE_LUNGE_PRESS, "Side lunge, press", RESOURCE_ID_FIGURE_SIDE_LUNGE_PRESS, false) \
  X(BENT_OVER_ROW, "Bent-over row", RESOURCE_ID_FIGURE_BENT_OVER_ROW, false)
