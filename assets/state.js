(function () {
  'use strict';

  var params = new URLSearchParams(location.search);
  var MONTHS = { min: '2026-11', max: '2027-01' };
  var RANGE = { min: '2026-11-01', max: '2027-01-31', firstMonday: '2026-10-26', lastMonday: '2027-01-25' };
  var TODAY = '2026-12-02';

  function pad(n) {
    return n < 10 ? '0' + n : '' + n;
  }
  function toDate(s) {
    var p = s.split('-');
    return new Date(Date.UTC(+p[0], +p[1] - 1, +p[2]));
  }
  function fmt(d) {
    return d.getUTCFullYear() + '-' + pad(d.getUTCMonth() + 1) + '-' + pad(d.getUTCDate());
  }
  function addDays(s, n) {
    var d = toDate(s);
    d.setUTCDate(d.getUTCDate() + n);
    return fmt(d);
  }
  function mondayOf(s) {
    var d = toDate(s);
    return addDays(s, -((d.getUTCDay() + 6) % 7));
  }
  function clamp(v, lo, hi) {
    return v < lo ? lo : v > hi ? hi : v;
  }

  var redirected = false;
  (function redirectFromQuery() {
    var m = location.pathname.match(/^(.*\/events\/)(index\.html)?$/);
    if (!m || (!params.has('view') && !params.has('date'))) return;
    var view = params.get('view') || 'agenda';
    var date = /^\d{4}-\d{2}-\d{2}$/.test(params.get('date') || '') ? params.get('date') : TODAY;
    date = clamp(date, RANGE.min, RANGE.max);
    var target;
    if (view === 'month') target = 'month/' + date.slice(0, 7) + '/';
    else if (view === 'week') target = 'week/' + clamp(mondayOf(date), RANGE.firstMonday, RANGE.lastMonday) + '/';
    else if (view === 'day') target = 'day/' + date + '/';
    else if (view === 'agenda') target = params.has('date') ? 'agenda/' + clamp(mondayOf(date), RANGE.firstMonday, RANGE.lastMonday) + '/' : '';
    else return;
    var rest = new URLSearchParams(params);
    rest.delete('view');
    rest.delete('date');
    var qs = rest.toString();
    redirected = true;
    if (target === '' && qs === '') {
      history.replaceState(null, '', m[1]);
      redirected = false;
      return;
    }
    location.replace(m[1] + target + (qs ? '?' + qs : ''));
  })();
  if (redirected) return;

  function listParam(name) {
    if (!params.has(name)) return null;
    var v = params.get(name);
    return v === '' ? [] : v.split(',');
  }

  var calendar = document.querySelector('.calendar');
  var promoBoxes = calendar ? Array.prototype.slice.call(calendar.querySelectorAll('.calendar-filter-check')) : [];
  var typeBoxes = calendar ? Array.prototype.slice.call(calendar.querySelectorAll('.calendar-type-check')) : [];

  function applyList(boxes, list, key) {
    if (list === null) return;
    boxes.forEach(function (b) {
      b.checked = list.indexOf(key(b)) !== -1;
    });
  }
  applyList(promoBoxes, listParam('promotion'), function (b) {
    return b.getAttribute('data-promo');
  });
  applyList(typeBoxes, listParam('type'), function (b) {
    return b.value;
  });

  var tzSelect = document.querySelector('[data-tz-select]');
  var tzControls = document.querySelectorAll('[data-tz-control]');
  var DEFAULT_TZ = 'America/New_York';
  var tz = params.get('tz');
  if (!tz) {
    try {
      tz = localStorage.getItem('rb-tz');
    } catch (e) {
      tz = null;
    }
  }
  tz = tz || DEFAULT_TZ;
  try {
    new Intl.DateTimeFormat('en-US', { timeZone: tz });
  } catch (e) {
    tz = DEFAULT_TZ;
  }

  function carryQuery() {
    var q = new URLSearchParams();
    var promos = promoBoxes.filter(function (b) { return b.checked; }).map(function (b) { return b.getAttribute('data-promo'); });
    if (promoBoxes.length && promos.length !== promoBoxes.length) q.set('promotion', promos.join(','));
    var types = typeBoxes.filter(function (b) { return b.checked; }).map(function (b) { return b.value; });
    if (typeBoxes.length && types.length !== typeBoxes.length) q.set('type', types.join(','));
    if (tz !== DEFAULT_TZ) q.set('tz', tz);
    return q.toString();
  }

  function syncLinks() {
    var qs = carryQuery();
    var scope = document.querySelectorAll('.calendar a[href], a[data-carry]');
    Array.prototype.forEach.call(scope, function (a) {
      var href = a.getAttribute('href');
      if (!href || href.charAt(0) === '#' || /^[a-z]+:/i.test(href)) return;
      var base = a.getAttribute('data-base');
      if (base === null) {
        base = href.split('?')[0];
        a.setAttribute('data-base', base);
      }
      a.setAttribute('href', base + (qs ? '?' + qs : ''));
    });
    var url = location.pathname + (qs ? '?' + qs : '') + location.hash;
    history.replaceState(null, '', url);
  }

  var FORMATS = {
    short: function (d, zone) {
      var parts = new Intl.DateTimeFormat('en-US', { timeZone: zone, hour: 'numeric', minute: '2-digit', hour12: true }).formatToParts(d);
      var h = '', m = '', ap = '';
      parts.forEach(function (p) {
        if (p.type === 'hour') h = p.value;
        if (p.type === 'minute') m = p.value;
        if (p.type === 'dayPeriod') ap = p.value.toLowerCase().charAt(0);
      });
      return h + (m === '00' ? '' : ':' + m) + ap;
    },
    long: function (d, zone) {
      return new Intl.DateTimeFormat('en-US', { timeZone: zone, hour: 'numeric', minute: '2-digit', hour12: true }).format(d);
    },
    zoned: function (d, zone) {
      return new Intl.DateTimeFormat('en-US', { timeZone: zone, hour: 'numeric', minute: '2-digit', hour12: true, timeZoneName: 'short' }).format(d);
    },
    datetime: function (d, zone) {
      return new Intl.DateTimeFormat('en-US', { timeZone: zone, weekday: 'long', month: 'long', day: 'numeric', hour: 'numeric', minute: '2-digit', hour12: true, timeZoneName: 'short' }).format(d);
    },
  };

  function applyTimes() {
    var els = document.querySelectorAll('time[data-t]');
    Array.prototype.forEach.call(els, function (el) {
      if (!el.hasAttribute('data-orig')) el.setAttribute('data-orig', el.textContent);
      if (tz === DEFAULT_TZ) {
        el.textContent = el.getAttribute('data-orig');
        return;
      }
      var d = new Date(el.getAttribute('data-t'));
      var f = FORMATS[el.getAttribute('data-fmt') || 'long'];
      el.textContent = f(d, tz);
    });
    var labels = document.querySelectorAll('[data-tz-label]');
    Array.prototype.forEach.call(labels, function (el) {
      var text = tz === DEFAULT_TZ ? 'Eastern time (ET)' : tz.replace(/_/g, ' ');
      el.textContent = text;
    });
  }

  if (tzSelect) {
    tzSelect.value = tz;
    Array.prototype.forEach.call(tzControls, function (c) {
      c.hidden = false;
    });
    tzSelect.addEventListener('change', function () {
      tz = tzSelect.value;
      try {
        localStorage.setItem('rb-tz', tz);
      } catch (e) {}
      applyTimes();
      syncLinks();
    });
  }

  promoBoxes.concat(typeBoxes).forEach(function (b) {
    b.addEventListener('change', syncLinks);
  });

  var copy = document.querySelector('[data-copy-citation]');
  if (copy) {
    copy.hidden = false;
    copy.addEventListener('click', function () {
      var src = document.getElementById(copy.getAttribute('data-copy-citation'));
      if (!src) return;
      var text = src.value || src.textContent;
      var done = function () {
        copy.textContent = 'Copied';
        setTimeout(function () {
          copy.textContent = 'Copy citation';
        }, 2000);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done);
      else {
        src.select();
        document.execCommand('copy');
        done();
      }
    });
  }

  applyTimes();
  if (calendar || params.has('tz')) syncLinks();
})();
