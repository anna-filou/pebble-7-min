// The owner's workouts: reading what was typed on the settings page, and packing it for the
// watch. No Pebble code here, so it can be tested on its own (test/custom-test.js).

var exerciseList = require('./exercise-list');

var MAX_WORKOUTS = 10;
var MAX_EXERCISES = 30;      // in one workout; the same limit as in shared/c/workouts.h
var MAX_BYTES = 3000;        // all of them, packed; the same limit as in shared/c/workouts.c
var MAX_NAME_BYTES = 39;     // longest name on the watch (NAME_BYTES in shared/c/workouts.h)
var MIN_SECONDS = 5;
var MAX_SECONDS = 600;
var NO_FIGURE = 255;
var SIDES = { left: 1, right: 2 };

// Names are compared without capitals, signs, spaces and plural endings, so "push up",
// "Pushups" and "Push-ups" are the same.
function simplify(name) {
  return name.toLowerCase().replace(/&/g, ' and ').split(/[^a-z0-9]+/)
      .map(function(word) { return word.replace(/(ch|sh|ss)es$/, '$1').replace(/([^s])s$/, '$1'); })
      .join('');
}

// Finds an exercise that is in the list: { id, side }, or null. A side ("left", "right") at
// the end counts for the exercises that have two sides.
function findExercise(name) {
  var match = /^(.*?)[\s,(]+(left|right)\)?$/i.exec(name);
  var candidates = [{ name: name, side: 0 }];
  if (match) {
    candidates.push({ name: match[1], side: SIDES[match[2].toLowerCase()] });
  }
  for (var c = 0; c < candidates.length; c++) {
    for (var i = 0; i < exerciseList.length; i++) {
      if (simplify(candidates[c].name) === simplify(exerciseList[i].name) &&
          (!candidates[c].side || exerciseList[i].sides)) {
        return { id: i, side: candidates[c].side };
      }
    }
  }
  return null;
}

// One line of the Exercises box: "Plank 45" -> { name, seconds, id, side }. Without a
// number, it takes the seconds in "duration". An empty line gives null.
function parseLine(line, duration) {
  var name = line.trim();
  var seconds = duration;
  var match = /^(.*?\S)[\s,:]+(\d{1,4})\s*(?:s|sec|secs|seconds)?\.?$/i.exec(name);
  if (match) {
    name = match[1].replace(/[\s,:]+$/, '');
    seconds = Math.min(MAX_SECONDS, Math.max(MIN_SECONDS, parseInt(match[2], 10)));
  }
  if (!name) {
    return null;
  }
  var found = findExercise(name);
  return {
    name: name,
    seconds: seconds,
    id: found ? found.id : NO_FIGURE,
    side: found ? found.side : 0
  };
}

function parseExercises(text, duration) {
  return (text || '').split(/\r?\n/).map(function(line) {
    return parseLine(line, duration);
  }).filter(Boolean).slice(0, MAX_EXERCISES);
}

// Text as UTF-8 bytes with a 0 at the end, cut to what fits without splitting a letter.
function nameBytes(text) {
  var bytes = [];
  var letters = Array.from ? Array.from(text) : text.split('');
  for (var i = 0; i < letters.length; i++) {
    var encoded = unescape(encodeURIComponent(letters[i]));
    if (bytes.length + encoded.length > MAX_NAME_BYTES) {
      break;
    }
    for (var j = 0; j < encoded.length; j++) {
      bytes.push(encoded.charCodeAt(j));
    }
  }
  bytes.push(0);
  return bytes;
}

// The workouts ([{ name, exercises: text }]) as bytes for the watch. The layout is
// described in shared/c/workouts.c. The first byte is only there because the watch can't
// receive an empty list. Workouts without exercises are left out.
function packWorkouts(workouts, duration) {
  var packed = [0];
  workouts.slice(0, MAX_WORKOUTS).forEach(function(workout, index) {
    var exercises = parseExercises(workout.exercises, duration);
    if (exercises.length === 0) {
      return;
    }
    var bytes = nameBytes(workout.name.trim() || 'Workout ' + (index + 1));
    bytes.push(exercises.length);
    exercises.forEach(function(exercise) {
      bytes.push(exercise.id, exercise.side, exercise.seconds % 256,
                 Math.floor(exercise.seconds / 256));
      bytes = bytes.concat(nameBytes(exercise.id === NO_FIGURE ? exercise.name : ''));
    });
    if (packed.length - 1 + bytes.length > MAX_BYTES) {
      console.log('No room on the watch for "' + workout.name + '"');
      return;
    }
    packed = packed.concat(bytes);
  });
  return packed;
}

module.exports = {
  MAX_WORKOUTS: MAX_WORKOUTS,
  NO_FIGURE: NO_FIGURE,
  parseLine: parseLine,
  parseExercises: parseExercises,
  packWorkouts: packWorkouts
};
