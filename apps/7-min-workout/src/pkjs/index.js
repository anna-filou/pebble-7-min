// The phone side: the settings page, without custom workouts. Everything is in shared/js/phone.js.

var Clay = require('@rebble/clay');

require('./shared/phone')(Clay, { name: '7 Min Workout', customWorkouts: false });
