// Runs inside the settings page. Clay calls it a "custom function", and an app can have
// only one, so it does four jobs:
//
// 1. Button colours (the same rule as in all PET Projects apps). Clay's main ("primary")
//    buttons, such as Save, are white text on orange, which is hard to read. This makes
//    them black on a lighter orange: #FF7E4D resting, #FF5F5F pressed.
//
// 2. Full-width items. Clay pads every item in a section 0.75rem on each side, and the
//    styles of selects, toggles, inputs, colours and sliders take that padding away with
//    rules just as strong, which only win if they come later in the page. In the Pebble
//    app on the phone they can come first, and those items are then inset twice. The rules
//    below are stronger, so they win wherever they end up. 1 and 2 are the same as
//    page-style.js in 3 Tasks and Dial Timer.
//
// 3. The custom workouts: shows the ones in use, adds and deletes them, writes a chosen
//    exercise into the box, and shows each workout's name above it.
//
// 4. How long the built-in workouts take with the chosen durations.
//
// Clay copies this function into the settings page and runs it there, so it must not use
// anything defined outside itself.

module.exports = function() {
  var clayConfig = this;

  var style = document.createElement('style');
  style.textContent =
    // 1. Button colours
    '#main-form .button.primary, #main-form .button[type=submit],' +
    ' #main-form button.primary, #main-form button[type=submit] {' +
    ' background-color: #FF7E4D; color: #000000;' +
    ' -webkit-tap-highlight-color: #FF5F5F; }' +
    '#main-form .button.primary:active, #main-form .button[type=submit]:active,' +
    ' #main-form button.primary:active, #main-form button[type=submit]:active {' +
    ' background-color: #FF5F5F; }' +
    // 2. Full-width items
    '.section > .component.component-select,' +
    ' .section > .component.component-toggle,' +
    ' .section > .component.component-input,' +
    ' .section > .component.component-color,' +
    ' .section > .component.component-slider { padding: 0; }' +
    // The settings outside a section, level with the page's heading.
    '#main-form > .component.component-select,' +
    ' #main-form > .component.component-toggle,' +
    ' #main-form > .component.component-color { padding: 0; margin: 0 -0.75rem; }' +
    '#main-form > .component.component-text { padding-bottom: 0.75rem; }' +
    '.section > .component.component-radio,' +
    ' .section > .component.component-checkbox { padding-right: 0.375rem; }';
  document.head.appendChild(style);

  // 4. The workout length
  clayConfig.on(clayConfig.EVENTS.AFTER_BUILD, function() {
    var duration = clayConfig.getItemByMessageKey('DURATION');
    var rest = clayConfig.getItemByMessageKey('REST');

    function show() {
      var workouts = clayConfig.meta.userData.builtIn;
      var lines = workouts.map(function(workout) {
        var seconds = Number(rest.get()) * (workout.steps.length - 1);
        workout.steps.forEach(function(step) {
          seconds += Math.floor(step * Number(duration.get()) / 30);  // as in workouts.c
        });
        var left = seconds % 60;
        return (workouts.length > 1 ? workout.name : 'Workout length') + ': <strong>' + Math.floor(seconds / 60) + ' min' +
               (left ? ' ' + left + ' s' : '') + '</strong>';
      });
      clayConfig.getItemById('length').set(lines.join('<br>'));
    }

    duration.on('change', show);
    rest.on('change', show);
    show();
  });

  // 3. The custom workouts
  clayConfig.on(clayConfig.EVENTS.AFTER_BUILD, function() {
    var addButton = clayConfig.getItemById('add');
    if (!addButton) {
      return;  // an app without them
    }
    var workouts = [];
    var shown = 0;   // the first ones are in use, the others are hidden

    function refresh() {
      workouts.forEach(function(workout, i) {
        workout.section.style.display = i < shown ? '' : 'none';
        workout.title.set(workout.name.get().replace(/&/g, '&amp;').replace(/</g, '&lt;') ||
                          'New workout');
      });
      addButton.$element[0].style.display = shown < workouts.length ? '' : 'none';
    }

    // The ones below move up, so there is never a gap.
    function remove(number) {
      for (var i = number; i < shown; i++) {
        var next = i + 1 < shown ? workouts[i + 1] : null;
        workouts[i].name.set(next ? next.name.get() : '');
        workouts[i].exercises.set(next ? next.exercises.get() : '');
      }
      shown--;
      refresh();
    }

    for (var number = 0; clayConfig.getItemById('title' + number); number++) {
      (function(i) {
        var title = clayConfig.getItemById('title' + i);
        var workout = {
          section: title.$element[0].parentNode,
          title: title,
          name: clayConfig.getItemByMessageKey('NAME' + i),
          exercises: clayConfig.getItemByMessageKey('EXERCISES' + i),
          chooser: clayConfig.getItemByMessageKey('ADD' + i)
        };
        workouts.push(workout);
        if (workout.name.get() || workout.exercises.get()) {
          shown = i + 1;
        }
        workout.name.on('input', refresh);
        workout.chooser.on('change', function() {
          var exercise = workout.chooser.get();
          if (exercise) {
            var text = workout.exercises.get().replace(/\s+$/, '');
            workout.exercises.set((text ? text + '\n' : '') + exercise);
            workout.chooser.set('');
          }
        });
        clayConfig.getItemById('delete' + i).on('click', function() { remove(i); });
      })(number);
    }

    addButton.on('click', function() {
      shown++;
      refresh();
      workouts[shown - 1].section.scrollIntoView();
    });
    refresh();
  });
};
