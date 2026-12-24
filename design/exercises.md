# Exercises for Work It's random workouts

A proposal, not in the app yet. No equipment except a wall and a sturdy chair. **Has a figure**
means that it is already in the apps. **L/R** means left and right, as two steps after each other.
**Holds still** means that the figure doesn't move, so it is quick to draw and very small.

"Full body" has no list: it takes turns between upper body, lower body, core and cardio.

## Upper body

| Exercise | How | |
| --- | --- | --- |
| Push-ups | | Has a figure |
| Push-up and rotation | | Has a figure |
| Triceps dips | On a chair | Has a figure |
| Plank with arm lift | | Has a figure |
| Wide push-ups | Hands wider than the shoulders | |
| Diamond push-ups | Hands together under the chest | |
| Pike push-ups | Hips high, head towards the floor | |
| Shoulder taps | In a push-up position, tap the opposite shoulder, taking turns | |
| Inchworms | Bend down, walk the hands out to a plank, and back | |
| Supermans | On the stomach, lift arms and legs | |
| Arm circles | Arms out to the sides, small circles | |

## Lower body

| Exercise | How | |
| --- | --- | --- |
| Squats | | Has a figure |
| Lunges | | Has a figure |
| Wall sit | | Has a figure, holds still |
| Step-ups | On a chair | Has a figure |
| Reverse lunge and twist | | Has a figure |
| Side lunges | Wide step to one side, taking turns | |
| Sumo squats | Feet wide, toes out | |
| Curtsy lunges | Step behind the other leg, taking turns | |
| Glute bridges | On the back, lift the hips | |
| Calf raises | Up on the toes and down | |
| Donkey kicks | On hands and knees, push one foot up to the ceiling | L/R |
| Side leg raises | Lying on the side, lift the top leg | L/R |

## Core

| Exercise | How | |
| --- | --- | --- |
| Crunches | | Has a figure |
| Plank | | Has a figure, holds still |
| Side plank | | Has a figure, holds still, L/R |
| Bicycle crunches | Elbow to the opposite knee, taking turns | |
| Sit-ups | All the way up | |
| Leg raises | On the back, straight legs up and down | |
| Flutter kicks | On the back, small quick kicks | |
| Russian twists | Sitting, leaning back, turn from side to side | |
| Heel touches | On the back, knees bent, reach for each heel | |
| Dead bug | On the back, lower the opposite arm and leg | |
| Bird dog | On hands and knees, reach out the opposite arm and leg | |

## Cardio

| Exercise | How | |
| --- | --- | --- |
| Jumping jacks | | Has a figure |
| High knees | | Has a figure |
| Butt kicks | Run on the spot, heels to the bottom | |
| Mountain climbers | In a push-up position, run the knees to the chest | |
| Burpees | Squat, plank, back, jump | |
| Skaters | Leap from side to side | |
| Jump squats | Squat, then jump | |
| Plank jacks | In a plank, jump the feet out and in | |
| Fast feet | Low squat, quick small steps | |
| Shadow boxing | Punches in the air, taking turns | |

## Stretching

| Exercise | How | |
| --- | --- | --- |
| Forward fold | Standing, hang down towards the toes | Holds still |
| Downward dog | Hands and feet on the floor, hips high | Holds still |
| Child's pose | Kneel, sit back, arms forward on the floor | Holds still |
| Cobra | On the stomach, push the chest up | Holds still |
| Cat-cow | On hands and knees, round and arch the back | |
| Butterfly | Sitting, soles together, knees out | Holds still |
| Knees to chest | On the back, hug the knees | Holds still |
| Quad stretch | Standing, hold one foot behind you | Holds still, L/R |
| Hamstring stretch | Sitting, one leg straight, reach for the foot | Holds still, L/R |
| Hip flexor stretch | Low lunge, back knee on the floor | Holds still, L/R |
| Calf stretch | Hands on a wall, one leg back | Holds still, L/R |
| Shoulder stretch | Pull one arm across the chest | Holds still, L/R |
| Triceps stretch | One hand down the back, pull the elbow | Holds still, L/R |
| Side bend | Standing, one arm over the head | Holds still, L/R |
| Seated twist | Sitting, turn over one bent knee | Holds still, L/R |

## More to choose from: Sworkit's library

[Sworkit's exercise library](https://sworkit.com/exercises) had 909 names in December 2026. Most need
equipment, are physiotherapy, or are the same exercise in small variations. Every exercise above is in
it, sometimes under another name (Russian twists are "Mason Twist", heel touches are "Ankle Taps").
These are the ones that need no equipment, look different from ours, and aren't above. The names are
Sworkit's. * means left and right.

| Type | Exercises |
| --- | --- |
| Upper body | Wall Push-ups, Archer Push-up, Spiderman Push-up, Dive Bomber Push-ups, Overhead Arm Clap, Reverse Plank, Bear Crawl, Crab Walk, Swimmer |
| Lower body | Good Mornings, Single Leg Bridge\*, Fire Hydrant\*, Clam Shells\*, Chair Pose, Squat with Back Kick, Frog Jumps, Single Leg Squats |
| Core | V Sit-up, Laying Toe Touch, Scissor Kicks, Hollow Body, In and Out Abs, Supine Windshield Wipers, Standing Side Crunch, Plank Knee Taps, Plank Walk Out |
| Cardio | Running in Place, Star Jumps, Squat Jacks, Lunge Jumps, Front Kicks, Skipping, Jump Rope Hops, Step Touch, Side Shuffle, Steam Engine, Windmill |
| Stretching | Pigeon Pose\*, Tree Pose\*, Warrior II\*, Triangle\*, Happy Baby Pose, Neck Stretch, Chest Stretch, Bridge Pose, Wide Leg Forward Fold, Thread The Needle, Lower Trunk Rotation |

## How a workout is put together (proposal)

- The exercise duration and the rest set on the phone (30 and 5 seconds by default). So 10
  minutes is 17 exercises, and the real length is the nearest that fits: 9:50.
- Nothing comes back until every exercise of that type has been used.
- An L/R exercise counts as two, and its sides follow each other.
- The dumbbell exercises stay in 7-Minute Advanced only.

## Room for the figures

The Pebble store allows 256 KB of resources. The 18 figures take 149 KB, because every frame stores the
whole drawing again. Stored once, with only how far each point moves from frame to frame, they take
23 KB and unpack to exactly the same files (tried; not in the app yet). A moving exercise then takes
about 1.5 KB, so 100 exercises fit, all moving. The watch can draw a figure that our own code unpacked
into memory (tried in the emulator on emery and basalt).
