// The phone side: shows the settings page, remembers what was set, and sends it to the
// watch when it is saved and every time the watch app opens.

var Clay = require('@rebble/clay');
var clayConfig = require('./config');
var textareaComponent = require('./textarea');
var pageScript = require('./page-script');
var custom = require('./custom');

// We open and close the page ourselves, because the workouts are packed for the watch first.
var clay = new Clay(clayConfig, pageScript, { autoHandleEvents: false });
clay.registerComponent(textareaComponent);

var STORAGE_KEY = 'settings';
var DEFAULTS = { rest: 10, ready: 10, workouts: [] };  // workouts: [{ name, exercises }]

function load() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY)) || DEFAULTS;
  } catch (e) {
    return DEFAULTS;
  }
}

function send(triesLeft) {
  var settings = load();
  Pebble.sendAppMessage({
    REST: settings.rest,
    READY: settings.ready,
    WORKOUTS: custom.packWorkouts(settings.workouts)
  }, function() {}, function() {
    if (triesLeft > 0) {
      setTimeout(function() { send(triesLeft - 1); }, 500);
    } else {
      console.log('The watch app is not open; it gets the settings when it opens');
    }
  });
}

Pebble.addEventListener('ready', function() {
  send(3);
});

Pebble.addEventListener('showConfiguration', function() {
  var settings = load();
  var values = { REST: String(settings.rest), READY: String(settings.ready) };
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
  function seconds(key, fallback) {
    var number = parseInt(value(key), 10);
    return number >= 0 ? number : fallback;
  }
  var workouts = [];
  for (var i = 0; i < custom.MAX_WORKOUTS; i++) {
    var workout = { name: value('NAME' + i).trim(), exercises: value('EXERCISES' + i) };
    if (workout.name || workout.exercises.trim()) {
      workouts.push(workout);
    }
  }
  localStorage.setItem(STORAGE_KEY, JSON.stringify({
    rest: seconds('REST', DEFAULTS.rest),
    ready: seconds('READY', DEFAULTS.ready),
    workouts: workouts
  }));
  send(3);
});
