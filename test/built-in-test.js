// Checks that shared/js/built-in.js has the same steps as the watch: node test/built-in-test.js

var assert = require('assert');
var fs = require('fs');
var path = require('path');
var builtIn = require('../shared/js/built-in');

var code = fs.readFileSync(path.join(__dirname, '../shared/c/workouts.c'), 'utf8');
['s_classic', 's_advanced'].forEach(function(name, i) {
  var table = new RegExp(name + '\\[\\] = \\{([^;]*)\\};').exec(code)[1];
  var steps = (table.match(/\d+ \}/g) || []).map(function(step) { return parseInt(step, 10); });
  assert.deepStrictEqual(steps, builtIn[i].steps);
});

console.log('ok');
