# Every exercise, in the order of the apps' lists. tools/export-figures.py reads it.
#
# The watch and the phone know an exercise by its place here, also in the custom workouts that
# are stored on a watch. So add new ones at the end of MORE, and don't move or remove any once the
# app is in the store: until the phone has sent the custom workouts again, they show other exercises.
#
# (name, type, notes). The type is where random workouts use it; NONE is for the ones that are only
# in 7-Minute Advanced. In the notes:
#   sides   it has a left and a right side, two steps after each other
#   jumps   both feet leave the floor. For a setting to leave those out, which comes later
#   dumbbells, kettlebell, short_band, long_band   it needs them: only in random workouts if they are switched on
#           (with two of them, either will do, whichever the figure shows)
# design/exercises.md says how each one goes. The drawings are in
# tools/mockup/exercises.py and more_exercises.py; one without a drawing shows only its name.

# What 7 Min Workout has
CLASSIC=[
    ('Jumping jacks','CARDIO','jumps'),
    ('Wall sit','LOWER_BODY',''),
    ('Push-ups','UPPER_BODY',''),
    ('Crunches','CORE',''),
    ('Step-ups','LOWER_BODY',''),
    ('Squats','LOWER_BODY',''),
    ('Triceps dips','UPPER_BODY',''),
    ('Plank','CORE',''),
    ('High knees','CARDIO','jumps'),
    ('Lunges','LOWER_BODY',''),
    ('Push-up and rotation','UPPER_BODY',''),
    ('Side plank','CORE','sides'),
]

# Work It has these too
MORE=[
    ('Reverse lunge and twist','LOWER_BODY',''),
    ('Push-up, row, burpee','NONE','dumbbells'),
    ('Deadlift, curl, press','NONE','sides dumbbells'),
    ('Plank with arm lift','UPPER_BODY',''),
    ('Side lunge, press','LOWER_BODY','dumbbells'),
    ('Bent-over row','UPPER_BODY','dumbbells'),

    ('Shoulder taps','UPPER_BODY',''),
    ('Inchworms','UPPER_BODY',''),
    ('Supermans','UPPER_BODY',''),
    ('Arm circles','UPPER_BODY',''),
    ('Reverse plank','UPPER_BODY',''),

    ('Side lunges','LOWER_BODY',''),
    ('Glute bridges','LOWER_BODY',''),
    ('Calf raises','LOWER_BODY',''),
    ('Donkey kicks','LOWER_BODY','sides'),
    ('Side leg raises','LOWER_BODY','sides'),
    ('Good mornings','LOWER_BODY',''),
    ('Fire hydrants','LOWER_BODY','sides'),
    ('Single leg squats','LOWER_BODY','sides'),

    ('Bicycle crunches','CORE',''),
    ('Sit-ups','CORE',''),
    ('Leg raises','CORE',''),
    ('Flutter kicks','CORE',''),
    ('Russian twists','CORE',''),
    ('Heel touches','CORE',''),
    ('Dead bug','CORE',''),
    ('Bird dog','CORE',''),
    ('Hollow body','CORE',''),
    ('In and out abs','CORE',''),
    ('Standing side crunches','CORE',''),

    ('Butt kicks','CARDIO','jumps'),
    ('Mountain climbers','CARDIO',''),
    ('Burpees','CARDIO','jumps'),
    ('Skaters','CARDIO','jumps'),
    ('Jump squats','CARDIO','jumps'),
    ('Plank jacks','CARDIO','jumps'),
    ('Shadow boxing','CARDIO',''),
    ('Front kicks','CARDIO',''),
    ('Jump rope hops','CARDIO','jumps'),
    ('Steam engine','CARDIO',''),
    ('Windmill','CARDIO',''),
    ('Lunge jumps','CARDIO','jumps'),

    ('Forward fold','STRETCHING',''),
    ('Downward dog','STRETCHING',''),
    ("Child's pose",'STRETCHING',''),
    ('Cobra','STRETCHING',''),
    ('Cat-cow','STRETCHING',''),
    ('Butterfly','STRETCHING',''),
    ('Knees to chest','STRETCHING',''),
    ('Quad stretch','STRETCHING','sides'),
    ('Hamstring stretch','STRETCHING','sides'),
    ('Hip flexor stretch','STRETCHING','sides'),
    ('Calf stretch','STRETCHING','sides'),
    ('Shoulder stretch','STRETCHING','sides'),
    ('Triceps stretch','STRETCHING','sides'),
    ('Side bend','STRETCHING','sides'),
    ('Seated twist','STRETCHING','sides'),
    ('Pigeon pose','STRETCHING','sides'),
    ('Tree pose','STRETCHING','sides'),
    ('Warrior II','STRETCHING','sides'),
    ('Neck stretch','STRETCHING','sides'),
    ('Chest stretch','STRETCHING',''),
    ('Thread the needle','STRETCHING','sides'),

    ('Diamond push-ups','UPPER_BODY',''),

    ('Bicep curls','UPPER_BODY','dumbbells'),
    ('Overhead press','UPPER_BODY','dumbbells'),
    ('Side raises','UPPER_BODY','dumbbells'),
    ('Front raises','UPPER_BODY','dumbbells kettlebell'),
    ('Bent-over flys','UPPER_BODY','dumbbells'),
    ('Triceps kickbacks','UPPER_BODY','dumbbells'),
    ('Triceps extensions','UPPER_BODY','dumbbells kettlebell'),
    ('Floor press','UPPER_BODY','dumbbells'),
    ('Goblet squats','LOWER_BODY','dumbbells kettlebell'),
    ('Deadlifts','LOWER_BODY','dumbbells kettlebell'),
    ('Wood chops','CORE','sides dumbbells kettlebell'),
    ('Plank rows','CORE','dumbbells'),

    ('One-arm row','UPPER_BODY','sides dumbbells kettlebell'),
    ('One-arm press','UPPER_BODY','sides dumbbells kettlebell'),
    ('Upright row','UPPER_BODY','dumbbells kettlebell'),
    ('Halo','UPPER_BODY','dumbbells kettlebell'),
    ('Kettlebell swings','LOWER_BODY','kettlebell'),
    ('Single leg deadlifts','LOWER_BODY','sides dumbbells kettlebell'),
    ('Thrusters','LOWER_BODY','dumbbells kettlebell'),
    ('Weighted sit-ups','CORE','dumbbells kettlebell'),
    ('Standing twists','CORE','dumbbells kettlebell'),
    ('Sumo squats','LOWER_BODY','dumbbells kettlebell'),

    ('Pull-aparts','UPPER_BODY','long_band'),
    ('External rotations','UPPER_BODY','short_band'),
    ('Pull-downs','UPPER_BODY','long_band'),
    ('Band squats','LOWER_BODY','short_band'),
    ('Side taps','LOWER_BODY','short_band'),
    ('Standing kickbacks','LOWER_BODY','sides short_band'),
    ('Clam shells','LOWER_BODY','sides short_band'),
    ('Squat and leg raise','LOWER_BODY','short_band'),
    ('Leg openers','CORE','short_band'),

    ('Band shoulder press','UPPER_BODY','long_band'),
    ('Band side raises','UPPER_BODY','long_band'),
    ('Band front raises','UPPER_BODY','long_band'),
    ('Band upright row','UPPER_BODY','long_band'),
    ('Band triceps extensions','UPPER_BODY','long_band'),
    ('Band bicep curls','UPPER_BODY','long_band'),
    ('Band bent-over row','UPPER_BODY','long_band'),
    ('Band seated row','UPPER_BODY','long_band'),
    ('Band front squats','LOWER_BODY','long_band'),
    ('Band lunges','LOWER_BODY','sides long_band'),
    ('Band deadlifts','LOWER_BODY','long_band'),
    ('Band good mornings','LOWER_BODY','long_band'),

    ('Weighted Russian twists','CORE','dumbbells kettlebell'),
    ('Weighted lunges','LOWER_BODY','dumbbells kettlebell'),
    ('Weighted side lunges','LOWER_BODY','dumbbells kettlebell'),
    ('Weighted calf raises','LOWER_BODY','dumbbells kettlebell'),
    ('Weighted glute bridges','LOWER_BODY','dumbbells kettlebell'),
    ('Weighted crunches','CORE','dumbbells kettlebell'),
    ('Weighted side bends','CORE','sides dumbbells kettlebell'),
    ('Hammer curls','UPPER_BODY','dumbbells'),
    ('Push press','UPPER_BODY','dumbbells'),
    ('One-arm curl','UPPER_BODY','halves kettlebell'),
    ('Band side bends','CORE','sides long_band'),
    ('Band Russian twists','CORE','long_band'),
]
