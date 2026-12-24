// Tests for shared/js/custom.js: node test/custom-test.js

var assert = require('assert');
var custom = require('../shared/js/custom');
var list = require('../shared/js/exercise-list');

function parsed(line) {
  var e = custom.parseLine(line, 30);
  return e && [e.id === custom.NO_FIGURE ? e.name : list[e.id].name, e.side, e.seconds];
}

// The seconds
assert.deepStrictEqual(parsed('Plank 45'), ['Plank', 0, 45]);
assert.deepStrictEqual(parsed('  Plank  '), ['Plank', 0, 30]);
assert.deepStrictEqual(parsed('Plank, 45s'), ['Plank', 0, 45]);
assert.deepStrictEqual(parsed('Plank: 90 sec'), ['Plank', 0, 90]);
assert.deepStrictEqual(parsed('Plank 1'), ['Plank', 0, 5]);
assert.deepStrictEqual(parsed('Plank 9999'), ['Plank', 0, 600]);
assert.deepStrictEqual(parsed('Bird dog 40'), ['Bird dog', 0, 40]);
assert.deepStrictEqual(parsed('21s'), ['21s', 0, 30]);
assert.strictEqual(parsed('   '), null);

assert.strictEqual(custom.parseLine('Plank', 45).seconds, 45);
assert.strictEqual(custom.parseLine('Plank 20', 45).seconds, 20);

// Names
assert.deepStrictEqual(parsed('push up 20'), ['Push-ups', 0, 20]);
assert.deepStrictEqual(parsed('PUSHUPS'), ['Push-ups', 0, 30]);
assert.deepStrictEqual(parsed('crunch'), ['Crunches', 0, 30]);
assert.deepStrictEqual(parsed('triceps dip'), ['Triceps dips', 0, 30]);
assert.deepStrictEqual(parsed('Push-up, row, burpee 60'), ['Push-up, row, burpee', 0, 60]);
list.forEach(function(exercise) {
  assert.deepStrictEqual(parsed(exercise.name), [exercise.name, 0, 30]);
});

// Sides
assert.deepStrictEqual(parsed('Side plank left'), ['Side plank', 1, 30]);
assert.deepStrictEqual(parsed('side plank, Right 45'), ['Side plank', 2, 45]);
assert.deepStrictEqual(parsed('Side plank (left)'), ['Side plank', 1, 30]);
assert.deepStrictEqual(parsed('Deadlift, curl, press, right 60'), ['Deadlift, curl, press', 2, 60]);
assert.deepStrictEqual(parsed('Squats left'), ['Squats left', 0, 30]);  // squats have no sides

// Packing
assert.deepStrictEqual(custom.packWorkouts([], 30), [0]);
assert.deepStrictEqual(custom.packWorkouts([{ name: 'Empty', exercises: ' \n' }], 30), [0]);
assert.deepStrictEqual(
    custom.packWorkouts([{ name: 'A', exercises: 'Wall sit 300\n\nHé 5' }], 30),
    [0, 65, 0, 2, 1, 0, 300 - 256, 1, 0, 255, 0, 5, 0, 72, 0xC3, 0xA9, 0]);
assert.strictEqual(custom.packWorkouts([{ name: '', exercises: 'Plank' }], 30)[1], 'W'.charCodeAt(0));

// Limits: 30 exercises, names cut without splitting a letter, and what doesn't fit is left out
var many = new Array(50).join('Plank\n') + 'Plank';
assert.strictEqual(custom.parseExercises(many, 30).length, 30);
var cut = custom.packWorkouts([{ name: new Array(41).join('é'), exercises: 'Plank' }], 30);
assert.strictEqual(cut.indexOf(0, 1), 1 + 38);
var long = { name: 'Long', exercises: new Array(31).join('An exercise with a very long name indeed\n') };
var big = custom.packWorkouts([long, long, long, long], 30);
assert(big.length <= 3001 && big.length > 2000);

console.log('ok');
