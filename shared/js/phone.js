// The phone side: shows the settings page, remembers what was set, and sends it to the
// watch when it is saved and every time the watch app opens. Each app starts it from its
// src/pkjs/index.js.

var makeConfig = require('./config');
var textareaComponent = require('./textarea');
var pageScript = require('./page-script');
var custom = require('./custom');
var builtIn = require('./built-in');

var STORAGE_KEY = 'settings';
// clock: 0 never, 1 always, 2 only when paused (up to version 0.2.2, true or false)
// duration, rest, longRest: in seconds; a long rest comes after every longRestEvery exercises
// equipment: the bits (EQUIPMENT in config.js) of what there is, for the random workouts
// workouts: [{ name, exercises }]
// bar, seconds: 0 or 1
// color: a number, 0xRRGGBB
var DEFAULTS = {
  duration: 30, rest: 5, longRest: 30, longRestEvery: 5, equipment: 0,
  clock: 1, bar: 0, seconds: 0, progress: false, color: 0, movePaused: false,
  workouts: []
};

var allWorkouts = false;  // Work It: also random and custom workouts, and long rests

function load() {
  var stored = {};
  try {
    stored = JSON.parse(localStorage.getItem(STORAGE_KEY)) || {};
  } catch (e) {
    console.log('Could not read the stored settings: ' + e);
  }
  var settings = {};
  Object.keys(DEFAULTS).forEach(function(key) {
    settings[key] = stored[key] === undefined ? DEFAULTS[key] : stored[key];
  });
  settings.clock = Number(settings.clock);  // true becomes 1, and false 0
  return settings;
}

function send(triesLeft) {
  var settings = load();
  var message = {
    DURATION: settings.duration,
    REST: settings.rest,
    CLOCK: settings.clock,
    BAR: settings.bar,
    SECONDS: settings.seconds,
    PROGRESS: settings.progress ? 1 : 0,
    COLOR: settings.color,
    MOVE_PAUSED: settings.movePaused ? 1 : 0,
    WORKOUTS: custom.packWorkouts(settings.workouts, settings.duration)
  };
  if (allWorkouts) {
    message.LONG_REST = settings.longRest;
    message.LONG_REST_EVERY = settings.longRestEvery;
    message.EQUIPMENT = settings.equipment;
  }
  Pebble.sendAppMessage(message, function() {}, function() {
    if (triesLeft > 0) {
      setTimeout(function() { send(triesLeft - 1); }, 500);
    } else {
      console.log('The watch app is not open; it gets the settings when it opens');
    }
  });
}

// app: { name, customWorkouts: true or false }
// Clay, Pebble's settings kit, comes from the app, because it isn't found from this folder.
module.exports = function(Clay, app) {
  allWorkouts = app.customWorkouts;
  // We open and close the page ourselves, because the workouts are packed for the watch first.
  var clay = new Clay(makeConfig(app), pageScript, {
    autoHandleEvents: false,
    // For the page script. 7 Min Workout has only the first one.
    userData: { builtIn: app.customWorkouts ? builtIn : builtIn.slice(0, 1) }
  });
  clay.registerComponent(textareaComponent);

  Pebble.addEventListener('ready', function() {
    send(3);
  });

  // The durations or the equipment were changed on the watch (only Work It can). It keeps
  // sending them until it gets them back.
  Pebble.addEventListener('appmessage', function(e) {
    var settings = load();
    settings.duration = e.payload.DURATION;
    settings.rest = e.payload.REST;
    settings.longRest = e.payload.LONG_REST;
    settings.longRestEvery = e.payload.LONG_REST_EVERY;
    settings.equipment = e.payload.EQUIPMENT;
    localStorage.setItem(STORAGE_KEY, JSON.stringify(settings));
    send(3);
  });

  Pebble.addEventListener('showConfiguration', function() {
    var settings = load();
    var values = {
      DURATION: String(settings.duration),
      REST: String(settings.rest),
      LONG_REST: String(settings.longRest),
      LONG_REST_EVERY: String(settings.longRestEvery),
      CLOCK: String(settings.clock),
      BAR: String(settings.bar),
      SECONDS: String(settings.seconds),
      PROGRESS: settings.progress,
      COLOR: settings.color,
      MOVE_PAUSED: settings.movePaused
    };
    makeConfig.EQUIPMENT.forEach(function(equipment) {
      values[equipment.key] = Boolean(settings.equipment & equipment.bit) !==
        Boolean(equipment.bitWhenOff);
    });
    for (var i = 0; i < custom.MAX_WORKOUTS; i++) {
      var workout = settings.workouts[i] || { name: '', exercises: '' };
      values['NAME' + i] = workout.name;
      values['EXERCISES' + i] = workout.exercises;
      values['ADD' + i] = '';
    }
    clay.setSettings(values);
    Pebble.openURL(clay.generateUrl());
  });

  Pebble.addEventListener('webviewclosed', function(e) {
    if (!e || !e.response) {
      return;  // closed without saving
    }
    var page;
    try {
      page = clay.getSettings(e.response, false);
    } catch (error) {
      console.log('Could not read the settings page: ' + error);
      return;
    }
    function value(key) {
      return page[key] && page[key].value !== undefined ? page[key].value : '';
    }
    var workouts = [];
    for (var i = 0; i < custom.MAX_WORKOUTS; i++) {
      var workout = { name: value('NAME' + i).trim(), exercises: value('EXERCISES' + i) };
      if (workout.name || workout.exercises.trim()) {
        workouts.push(workout);
      }
    }
    var equipmentBits = 0;
    makeConfig.EQUIPMENT.forEach(function(equipment) {
      equipmentBits += Boolean(value(equipment.key)) !== Boolean(equipment.bitWhenOff) ?
        equipment.bit : 0;
    });
    if (equipmentBits === 16) {  // everything is off: then there are only the bodyweight exercises
      equipmentBits = 0;
    }
    var rest = parseInt(value('REST'), 10);
    var longRest = parseInt(value('LONG_REST'), 10);
    var clock = parseInt(value('CLOCK'), 10);
    localStorage.setItem(STORAGE_KEY, JSON.stringify({
      duration: Number(value('DURATION')) || DEFAULTS.duration,
      rest: rest >= 0 ? rest : DEFAULTS.rest,
      longRest: longRest >= 0 ? longRest : DEFAULTS.longRest,
      longRestEvery: Number(value('LONG_REST_EVERY')) || DEFAULTS.longRestEvery,
      equipment: equipmentBits,
      clock: clock >= 0 ? clock : DEFAULTS.clock,
      bar: Number(value('BAR')),
      seconds: Number(value('SECONDS')),
      progress: Boolean(value('PROGRESS')),
      // Black-and-white watches have no colour on the page.
      color: page.COLOR ? Number(value('COLOR')) : load().color,
      movePaused: Boolean(value('MOVE_PAUSED')),
      workouts: workouts
    }));
    send(3);
  });
};
