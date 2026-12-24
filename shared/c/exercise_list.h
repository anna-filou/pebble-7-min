// Made by tools/export-figures.py from tools/exercise_list.py. Change them there, not here.
#pragma once

// X(id, name, figure or 0, has a left and a right side, type in random workouts)
#define CLASSIC_EXERCISES(X) \
  X(JUMPING_JACKS, "Jumping jacks", RESOURCE_ID_FIGURE_JUMPING_JACKS, false, CARDIO) \
  X(WALL_SIT, "Wall sit", RESOURCE_ID_FIGURE_WALL_SIT, false, LOWER_BODY) \
  X(PUSH_UPS, "Push-ups", RESOURCE_ID_FIGURE_PUSH_UPS, false, UPPER_BODY) \
  X(CRUNCHES, "Crunches", RESOURCE_ID_FIGURE_CRUNCHES, false, CORE) \
  X(STEP_UPS, "Step-ups", RESOURCE_ID_FIGURE_STEP_UPS, false, LOWER_BODY) \
  X(SQUATS, "Squats", RESOURCE_ID_FIGURE_SQUATS, false, LOWER_BODY) \
  X(TRICEPS_DIPS, "Triceps dips", RESOURCE_ID_FIGURE_TRICEPS_DIPS, false, UPPER_BODY) \
  X(PLANK, "Plank", RESOURCE_ID_FIGURE_PLANK, false, CORE) \
  X(HIGH_KNEES, "High knees", RESOURCE_ID_FIGURE_HIGH_KNEES, false, CARDIO) \
  X(LUNGES, "Lunges", RESOURCE_ID_FIGURE_LUNGES, false, LOWER_BODY) \
  X(PUSH_UP_AND_ROTATION, "Push-up and rotation", RESOURCE_ID_FIGURE_PUSH_UP_AND_ROTATION, false, UPPER_BODY) \
  X(SIDE_PLANK, "Side plank", RESOURCE_ID_FIGURE_SIDE_PLANK, true, CORE)

#define MORE_EXERCISES(X) \
  X(REVERSE_LUNGE_AND_TWIST, "Reverse lunge and twist", RESOURCE_ID_FIGURE_REVERSE_LUNGE_AND_TWIST, false, LOWER_BODY) \
  X(PUSH_UP_ROW_BURPEE, "Push-up, row, burpee", RESOURCE_ID_FIGURE_PUSH_UP_ROW_BURPEE, false, NONE) \
  X(DEADLIFT_CURL_PRESS, "Deadlift, curl, press", RESOURCE_ID_FIGURE_DEADLIFT_CURL_PRESS, true, NONE) \
  X(PLANK_WITH_ARM_LIFT, "Plank with arm lift", RESOURCE_ID_FIGURE_PLANK_WITH_ARM_LIFT, false, UPPER_BODY) \
  X(SIDE_LUNGE_PRESS, "Side lunge, press", RESOURCE_ID_FIGURE_SIDE_LUNGE_PRESS, false, NONE) \
  X(BENT_OVER_ROW, "Bent-over row", RESOURCE_ID_FIGURE_BENT_OVER_ROW, false, NONE) \
  X(SHOULDER_TAPS, "Shoulder taps", 0, false, UPPER_BODY) \
  X(INCHWORMS, "Inchworms", 0, false, UPPER_BODY) \
  X(SUPERMANS, "Supermans", 0, false, UPPER_BODY) \
  X(ARM_CIRCLES, "Arm circles", 0, false, UPPER_BODY) \
  X(REVERSE_PLANK, "Reverse plank", 0, false, UPPER_BODY) \
  X(OVERHEAD_ARM_CLAPS, "Overhead arm claps", 0, false, UPPER_BODY) \
  X(SIDE_LUNGES, "Side lunges", 0, false, LOWER_BODY) \
  X(GLUTE_BRIDGES, "Glute bridges", 0, false, LOWER_BODY) \
  X(CALF_RAISES, "Calf raises", 0, false, LOWER_BODY) \
  X(DONKEY_KICKS, "Donkey kicks", 0, true, LOWER_BODY) \
  X(SIDE_LEG_RAISES, "Side leg raises", 0, true, LOWER_BODY) \
  X(GOOD_MORNINGS, "Good mornings", 0, false, LOWER_BODY) \
  X(FIRE_HYDRANTS, "Fire hydrants", 0, true, LOWER_BODY) \
  X(SINGLE_LEG_SQUATS, "Single leg squats", 0, true, LOWER_BODY) \
  X(BICYCLE_CRUNCHES, "Bicycle crunches", 0, false, CORE) \
  X(SIT_UPS, "Sit-ups", 0, false, CORE) \
  X(LEG_RAISES, "Leg raises", 0, false, CORE) \
  X(FLUTTER_KICKS, "Flutter kicks", 0, false, CORE) \
  X(RUSSIAN_TWISTS, "Russian twists", 0, false, CORE) \
  X(HEEL_TOUCHES, "Heel touches", 0, false, CORE) \
  X(DEAD_BUG, "Dead bug", 0, false, CORE) \
  X(BIRD_DOG, "Bird dog", 0, false, CORE) \
  X(HOLLOW_BODY, "Hollow body", 0, false, CORE) \
  X(IN_AND_OUT_ABS, "In and out abs", 0, false, CORE) \
  X(STANDING_SIDE_CRUNCHES, "Standing side crunches", 0, false, CORE) \
  X(BUTT_KICKS, "Butt kicks", 0, false, CARDIO) \
  X(MOUNTAIN_CLIMBERS, "Mountain climbers", 0, false, CARDIO) \
  X(BURPEES, "Burpees", 0, false, CARDIO) \
  X(SKATERS, "Skaters", 0, false, CARDIO) \
  X(JUMP_SQUATS, "Jump squats", 0, false, CARDIO) \
  X(PLANK_JACKS, "Plank jacks", 0, false, CARDIO) \
  X(SHADOW_BOXING, "Shadow boxing", 0, false, CARDIO) \
  X(FRONT_KICKS, "Front kicks", 0, false, CARDIO) \
  X(JUMP_ROPE_HOPS, "Jump rope hops", 0, false, CARDIO) \
  X(STEP_TOUCH, "Step touch", 0, false, CARDIO) \
  X(STEAM_ENGINE, "Steam engine", 0, false, CARDIO) \
  X(WINDMILL, "Windmill", 0, false, CARDIO) \
  X(LUNGE_JUMPS, "Lunge jumps", 0, false, CARDIO) \
  X(FORWARD_FOLD, "Forward fold", 0, false, STRETCHING) \
  X(DOWNWARD_DOG, "Downward dog", 0, false, STRETCHING) \
  X(CHILDS_POSE, "Child's pose", 0, false, STRETCHING) \
  X(COBRA, "Cobra", 0, false, STRETCHING) \
  X(CAT_COW, "Cat-cow", 0, false, STRETCHING) \
  X(BUTTERFLY, "Butterfly", 0, false, STRETCHING) \
  X(KNEES_TO_CHEST, "Knees to chest", 0, false, STRETCHING) \
  X(QUAD_STRETCH, "Quad stretch", 0, true, STRETCHING) \
  X(HAMSTRING_STRETCH, "Hamstring stretch", 0, true, STRETCHING) \
  X(HIP_FLEXOR_STRETCH, "Hip flexor stretch", 0, true, STRETCHING) \
  X(CALF_STRETCH, "Calf stretch", 0, true, STRETCHING) \
  X(SHOULDER_STRETCH, "Shoulder stretch", 0, true, STRETCHING) \
  X(TRICEPS_STRETCH, "Triceps stretch", 0, true, STRETCHING) \
  X(SIDE_BEND, "Side bend", 0, true, STRETCHING) \
  X(SEATED_TWIST, "Seated twist", 0, true, STRETCHING) \
  X(PIGEON_POSE, "Pigeon pose", 0, true, STRETCHING) \
  X(TREE_POSE, "Tree pose", 0, true, STRETCHING) \
  X(WARRIOR_II, "Warrior II", 0, true, STRETCHING) \
  X(NECK_STRETCH, "Neck stretch", 0, true, STRETCHING) \
  X(CHEST_STRETCH, "Chest stretch", 0, false, STRETCHING) \
  X(THREAD_THE_NEEDLE, "Thread the needle", 0, true, STRETCHING)
