// Replaces each <input type="month"> with a Month list and a Year list,
// so any month of any year (2000-2100) can be picked in every browser.
// The form still sends month=YYYY-MM, so the Django views do not change.
document.querySelectorAll('input[type="month"]').forEach(function (input) {
    var names = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
        'August', 'September', 'October', 'November', 'December'];
    var today = new Date();
    var parts = input.value.split('-');
    var year = Number(parts[0]) || today.getFullYear();
    var month = Number(parts[1]) || today.getMonth() + 1;
    var look = getComputedStyle(input);

    function makeList(label) {
        var list = document.createElement('select');
        list.setAttribute('aria-label', label);
        ['padding', 'border', 'borderRadius', 'fontSize'].forEach(function (p) {
            list.style[p] = look[p];
        });
        list.style.background = '#fff';
        list.style.fontFamily = 'inherit';
        list.style.flex = '1';
        return list;
    }

    var monthList = makeList('Month');
    names.forEach(function (name, i) {
        monthList.add(new Option(name, String(i + 1).padStart(2, '0')));
    });
    monthList.value = String(month).padStart(2, '0');

    var yearList = makeList('Year of the month');
    for (var y = 2000; y <= 2100; y++) {
        yearList.add(new Option(y, y));
    }
    yearList.value = year;

    function update() {
        input.value = yearList.value + '-' + monthList.value;
    }
    monthList.addEventListener('change', update);
    yearList.addEventListener('change', update);

    // Keep the original field (hidden) as the value that gets submitted.
    monthList.id = input.id;
    input.removeAttribute('id');
    input.type = 'hidden';
    var row = document.createElement('span');
    row.style.display = 'flex';
    row.style.gap = '8px';
    row.append(monthList, yearList);
    input.after(row);
    update();
});
