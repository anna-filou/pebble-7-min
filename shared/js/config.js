// The settings page, described for Clay (Pebble's official settings kit). The function at
// the end makes the page for one app: both have the first section, and only Work It has the
// custom workouts.
//
// Everything is a stock Clay piece except "textarea", a box with several lines, which Clay
// doesn't have (textarea.js, the same file as in 3 Tasks and Notes++).
//
// Clay can't add sections while the page is open, so the page always holds the most
// workouts there can be, and page-script.js shows only the ones in use.

var exerciseList = require('./exercise-list');
var MAX_WORKOUTS = require('./custom').MAX_WORKOUTS;

function secondsOptions(values) {
  return values.map(function(value) {
    return { label: value === 0 ? 'None' : value + ' s', value: String(value) };
  });
}

// "Choose…", then every exercise with a figure; the ones with two sides once for each side.
function exerciseOptions() {
  var options = [{ label: 'Choose…', value: '' }];
  exerciseList.forEach(function(exercise) {
    (exercise.sides ? [' left', ' right'] : ['']).forEach(function(side) {
      options.push({ label: exercise.name + side, value: exercise.name + side });
    });
  });
  return options;
}

function workoutSection(number) {
  return {
    type: 'section',
    items: [
      { type: 'heading', id: 'title' + number, defaultValue: 'New workout' },
      {
        type: 'input',
        messageKey: 'NAME' + number,
        label: 'Name',
        defaultValue: '',
        attributes: { maxlength: 30 }
      },
      {
        type: 'textarea',
        messageKey: 'EXERCISES' + number,
        label: 'Exercises',
        description: 'One per line, in order. A number at the end is the seconds; ' +
                     'without one it’s&nbsp;30.',
        defaultValue: '',
        rows: 7
      },
      {
        type: 'select',
        messageKey: 'ADD' + number,
        label: 'Add an exercise',
        defaultValue: '',
        options: exerciseOptions()
      },
      { type: 'button', id: 'delete' + number, defaultValue: 'Delete workout', primary: false }
    ]
  };
}

var duringAWorkout = [
  {
    type: 'section',
    items: [
      { type: 'heading', defaultValue: 'During a workout' },
      {
        type: 'select',
        messageKey: 'REST',
        label: 'Rest between exercises',
        defaultValue: '10',
        options: secondsOptions([0, 5, 10, 15, 20, 30, 45, 60])
      },
      {
        type: 'select',
        messageKey: 'BAR',
        label: 'Countdown',
        description: 'The bar is at the bottom. It gets shorter during an exercise, and grows ' +
                     'during a&nbsp;rest.',
        defaultValue: '0',
        options: [{ label: 'Ring', value: '0' }, { label: 'Bar', value: '1' }]
      },
      {
        type: 'color',
        messageKey: 'COLOR',
        label: 'Colour of the countdown',
        description: 'During an exercise. Rests are white on&nbsp;black.',
        defaultValue: '000000',
        // Only colours that are dark enough to read on white, and no reds: they are hard to see
        // on a Pebble, and with a red backlight.
        layout: [
          ['000000', '555555', '0055AA', '0000FF'],
          ['5500AA', 'AA00AA', '005555', '005500']
        ],
        capabilities: ['COLOR']
      },
      {
        type: 'toggle',
        messageKey: 'PROGRESS',
        label: 'Show workout progress',
        description: 'A thin bar at the top that fills up until the workout is&nbsp;done.',
        defaultValue: false
      },
      {
        type: 'select',
        messageKey: 'SECONDS',
        label: 'Time left in',
        description: 'The minutes left in the workout, or the seconds left in the exercise ' +
                     'or&nbsp;rest.',
        defaultValue: '0',
        options: [{ label: 'The workout', value: '0' }, { label: 'The exercise', value: '1' }]
      },
      {
        type: 'select',
        messageKey: 'CLOCK',
        label: 'Show the clock',
        description: 'The time, and the time left in the workout. Without it, the figure is ' +
                     'larger, and only one of the times left is&nbsp;shown.',
        defaultValue: '1',
        // The same numbers as in workouts.c.
        options: [
          { label: 'Always', value: '1' },
          { label: 'Only when paused', value: '2' },
          { label: 'Never', value: '0' }
        ]
      },
      {
        type: 'toggle',
        messageKey: 'MOVE_PAUSED',
        label: 'Keep moving while paused',
        description: 'The figure goes on showing the exercise. Uses more&nbsp;battery.',
        defaultValue: false
      }
    ]
  }
];

function customWorkouts() {
  var items = [{
    type: 'text',
    defaultValue: 'The 7-Minute Workout and 7-Minute Advanced are built in. Your own workouts ' +
                  'appear below them in the list on the&nbsp;watch.'
  }];
  for (var number = 0; number < MAX_WORKOUTS; number++) {
    items.push(workoutSection(number));
  }
  items.push({ type: 'button', id: 'add', defaultValue: '+ Add custom workout', primary: false });
  return items;
}

// app: { name, customWorkouts: true or false }
module.exports = function(app) {
  return [{ type: 'heading', defaultValue: app.name }].concat(
    duringAWorkout,
    app.customWorkouts ? customWorkouts() : [],
    [{ type: 'submit', defaultValue: 'Save' }]
  );
};
