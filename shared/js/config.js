// The settings page, described for Clay (Pebble's official settings kit). The function at
// the end makes the page for one app: both have the same settings, and only Work It has the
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

// "Choose…", then every exercise by name; the ones with two sides once for each side.
function exerciseOptions() {
  var options = [{ label: 'Choose…', value: '' }];
  exerciseList.slice().sort(function(a, b) {
    return a.name < b.name ? -1 : 1;
  }).forEach(function(exercise) {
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
                     'without one, it’s the exercise duration&nbsp;above.',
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

function longRestItems() {
  return [
    {
      type: 'select',
      messageKey: 'LONG_REST',
      label: 'Long rest',
      description: 'Not in the 7-minute workouts.',
      defaultValue: '30',
      options: secondsOptions([0, 15, 20, 30, 45, 60, 90, 120])
    },
    {
      type: 'select',
      messageKey: 'LONG_REST_EVERY',
      label: 'Long rest every',
      defaultValue: '5',
      options: [2, 3, 4, 5, 6, 8, 10].map(function(count) {
        return { label: count + ' exercises', value: String(count) };
      })
    }
  ];
}

function durationSection(app) {
  return { type: 'section', items: [
    {
      type: 'select',
      messageKey: 'DURATION',
      label: 'Exercise duration',
      // In 7-Minute Advanced, each side takes the whole duration.
      description: (app.customWorkouts ? 'Side plank in the 7-Minute Workout' : 'Side plank') +
                   ': half on the left, half on the&nbsp;right.',
      defaultValue: '30',
      options: secondsOptions([15, 20, 30, 40, 45, 50, 60])
    },
    {
      type: 'select',
      messageKey: 'REST',
      label: 'Rest between exercises',
      defaultValue: '5',
      options: secondsOptions([0, 5, 10, 15, 20, 30, 45, 60])
    }
  ].concat(app.customWorkouts ? longRestItems() : [], [
    { type: 'text', id: 'length', defaultValue: '' }  // page-script.js fills it in
  ]) };
}

// What the random workouts can use. phone.js adds the bits of the ones that are switched on, and
// the watch gets that number (EQUIPMENT_... in random_workout.h). Bodyweight is the other way
// round: its bit means that it is off.
var EQUIPMENT = [
  { key: 'BODYWEIGHT', label: 'Bodyweight', bit: 16, bitWhenOff: true },
  { key: 'DUMBBELLS', label: 'Dumbbells', bit: 1 },
  { key: 'KETTLEBELL', label: 'Kettlebell', bit: 2 },
  { key: 'SHORT_BAND', label: 'Short band', bit: 4 },
  { key: 'LONG_BAND', label: 'Long band', bit: 8 }
];

function equipmentSection() {
  return { type: 'section', items: [
    { type: 'heading', size: 4, defaultValue: 'Equipment' }
  ].concat(EQUIPMENT.map(function(equipment) {
    return {
      type: 'toggle',
      messageKey: equipment.key,
      label: equipment.label,
      defaultValue: false
    };
  })) };
}

function countdownSection() {
  return { type: 'section', items: [
    {
      type: 'select',
      messageKey: 'BAR',
      label: 'Countdown style',
      defaultValue: '0',
      options: [{ label: 'Ring', value: '0' }, { label: 'Bar', value: '1' }]
    },
    {
      type: 'color',
      messageKey: 'COLOR',
      label: 'Countdown color',
      defaultValue: '000000',
      // Only colours that stand out on white, also one shade lighter (the progress bar).
      layout: [
        ['000000', '555555', 'AA5500', 'FF0000'],
        ['FF5500', 'FFAA00', '00AA00', '005500'],
        ['005555', '00AAAA', '00AAFF', '0055AA'],
        ['0000FF', '5500AA', 'AA00AA', 'FF00AA']
      ],
      capabilities: ['COLOR']
    }
  ] };
}

function otherSection() {
  return { type: 'section', items: [
    {
      type: 'toggle',
      messageKey: 'PROGRESS',
      label: 'Show workout progress bar',
      defaultValue: false
    },
    {
      type: 'select',
      messageKey: 'SECONDS',
      label: 'Show time left in',
      defaultValue: '0',
      options: [{ label: 'The workout', value: '0' }, { label: 'The exercise', value: '1' }]
    },
    {
      type: 'select',
      messageKey: 'CLOCK',
      label: 'Show clock bar',
      description: 'Includes the remaining duration on rectangular&nbsp;watches.',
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
      label: 'Animate exercise while paused',
      defaultValue: false
    }
  ] };
}

function customWorkouts() {
  var items = [{
    type: 'text',
    defaultValue: 'Your own workouts appear on the watch at the end of the list, below ' +
                  '7-Minute&nbsp;Advanced.'
  }];
  for (var number = 0; number < MAX_WORKOUTS; number++) {
    items.push(workoutSection(number));
  }
  items.push({ type: 'button', id: 'add', defaultValue: '+ Add custom workout', primary: false });
  return items;
}

// app: { name, customWorkouts: true or false }
module.exports = function(app) {
  return [
    { type: 'heading', defaultValue: app.name },
    durationSection(app)
  ].concat(app.customWorkouts ? [equipmentSection()] : [], [
    countdownSection(),
    otherSection()
  ],
    app.customWorkouts ? customWorkouts() : [],
    [{ type: 'submit', defaultValue: 'Save' }]
  );
};

module.exports.EQUIPMENT = EQUIPMENT;
