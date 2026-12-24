// The seconds of each step in the built-in workouts, for the workout length on the settings page.
// The same as in shared/c/workouts.c, for exercises of 30 seconds (test/built-in-test.js checks it).

module.exports = [
  {
    name: '7-Minute Workout',
    steps: [30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 15, 15]
  },
  {
    name: '7-Minute Advanced',
    steps: [30, 30, 60, 30, 60, 60, 30, 60, 60]
  }
];
