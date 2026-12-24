// The phone side: the settings page, with custom workouts. Everything is in shared/js/phone.js.

var Clay = require('@rebble/clay');

require('./shared/phone')(Clay, { name: 'Work It', customWorkouts: true });
