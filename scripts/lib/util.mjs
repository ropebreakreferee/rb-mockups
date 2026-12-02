export const esc = (s) =>
  String(s ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');

export const MOCK_TODAY = '2026-12-02';
export const MOCK_NOW_HOUR = 15;
export const RANGE_START = '2026-11-01';
export const RANGE_END = '2027-01-31';
export const ET_OFFSET_HOURS = 5;

const DAY = 86400000;
export const parseDate = (s) => {
  const [y, m, d] = s.split('-').map(Number);
  return new Date(Date.UTC(y, m - 1, d));
};
export const fmtDate = (d) => d.toISOString().slice(0, 10);
export const addDays = (s, n) => fmtDate(new Date(parseDate(s).getTime() + n * DAY));
export const dow = (s) => (parseDate(s).getUTCDay() + 6) % 7;
export const mondayOf = (s) => addDays(s, -dow(s));
export const monthOf = (s) => s.slice(0, 7);
export const addMonths = (ym, n) => {
  const [y, m] = ym.split('-').map(Number);
  const d = new Date(Date.UTC(y, m - 1 + n, 1));
  return d.toISOString().slice(0, 7);
};
export const daysBetween = (a, b) => Math.round((parseDate(b) - parseDate(a)) / DAY);
export function* eachDay(a, b) {
  for (let d = a; d <= b; d = addDays(d, 1)) yield d;
}

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
export const monthName = (s) => MONTHS[parseDate(s.length === 7 ? s + '-01' : s).getUTCMonth()];
export const dayName = (s) => DAYS[dow(s)];
export const dayNum = (s) => parseDate(s).getUTCDate();
export const longDate = (s) => `${dayName(s)}, ${monthName(s)} ${dayNum(s)}, ${s.slice(0, 4)}`;
export const midDate = (s) => `${dayName(s).slice(0, 3)} ${monthName(s).slice(0, 3)} ${dayNum(s)}`;
export const shortMD = (s) => `${monthName(s).slice(0, 3)} ${dayNum(s)}`;

export const hm = (t) => t.split(':').map(Number);
export const decimalHour = (t) => {
  const [h, m] = hm(t);
  return h + m / 60;
};
export function clock12(t) {
  const [h, m] = hm(t);
  const ap = h >= 12 ? 'PM' : 'AM';
  const hh = h % 12 === 0 ? 12 : h % 12;
  return `${hh}:${String(m).padStart(2, '0')} ${ap}`;
}
export function clockShort(t) {
  const [h, m] = hm(t);
  const ap = h >= 12 ? 'p' : 'a';
  const hh = h % 12 === 0 ? 12 : h % 12;
  return m ? `${hh}:${String(m).padStart(2, '0')}${ap}` : `${hh}${ap}`;
}
export function addMinutes(t, mins) {
  const [h, m] = hm(t);
  const total = h * 60 + m + mins;
  const nh = Math.floor(total / 60) % 24;
  return `${String(nh).padStart(2, '0')}:${String(total % 60).padStart(2, '0')}`;
}
export function toUtcIso(date, time) {
  const [h, m] = hm(time);
  const d = new Date(Date.UTC(...date.split('-').map((v, i) => (i === 1 ? Number(v) - 1 : Number(v))), h + ET_OFFSET_HOURS, m));
  return d.toISOString().replace('.000Z', 'Z');
}

export const slugify = (s) =>
  s
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '');

export const plural = (n, one, many = one + 's') => `${n} ${n === 1 ? one : many}`;
