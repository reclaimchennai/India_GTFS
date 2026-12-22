#!/usr/bin/env python3
"""Mumbai suburban rail: TracksideTransport's community feed, with Central Railway's "X" trains taken off Sundays.

    python3 tools/mumbai_suburban.py [Mumbai-Suburban-Rail-GTFS checkout] [out dir]

Source: https://github.com/TracksideTransport/Mumbai-Suburban-Rail-GTFS (ODbL 1.0): the railways' own public time
table PDFs and OpenStreetMap; no app data. The feed built before 22 Dec 2026 came from an export of the m-Indicator
app and must not be used again (issue #5).

What is changed: Central Railway prints an X in the header of some trains. The source ignores it as "meaning not
stated", but the railway's own key (ABBREVIATIONS.pdf, in Rush Hour's parser/data) states it: X "will not run on
Sunday / Holiday", XX "will not run on Saturday / Sunday / Holiday". The marks are read from the source's parsed sheets.
Gavhan (Port line) is added: the source leaves it out because OpenStreetMap has no station there; the times are the Port
line sheet's, the position is Wikipedia's (Gavan railway station, CC BY-SA 4.0).
Marathi and Hindi station names (tools/mumbai_suburban_names.csv) are OpenStreetMap's and our own.
"""
import csv, json, math, os, shutil, sys

SRC = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else '~/Desktop/projects/Mumbai-Suburban-Rail-GTFS')
OUT = sys.argv[2] if len(sys.argv) > 2 else 'build/suburban/mumbai'
HERE = os.path.dirname(os.path.abspath(__file__))
# Central Railway's list of holidays run to the Sunday schedule, as the source gives it, plus 1 May 2027 (a Saturday)
HOLIDAYS = ['20261225', '20270126', '20270326', '20270407', '20270414', '20270501']

marks = {}
for f in ('cr_ml_dn', 'cr_ml_up', 'cr_hb_dn', 'cr_hb_up', 'cr_thl'):
    for tb in json.load(open(os.path.join(SRC, 'data/timetables/parsed', f + '.json')))['tables']:
        for t in tb['trains']:
            m = 'XX' if 'XX' in t['head'] or t['head'].count('X') > 1 else 'X' if 'X' in t['head'] else None
            if m: marks[t['number']] = m
marks['95801'] = 'XX'  # printed XX on page 8 of the main line DN sheet; the source's parser kept one X

shutil.rmtree(OUT, ignore_errors=True); shutil.copytree(os.path.join(SRC, 'gtfs'), OUT)
P = lambda n: os.path.join(OUT, n)
def read(n):
    with open(P(n), newline='', encoding='utf-8-sig') as fh:
        r = csv.DictReader(fh); rows = list(r); return r.fieldnames, rows
def write(n, hdr, rows):
    with open(P(n), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, hdr, lineterminator='\n'); w.writeheader(); w.writerows(rows)

# trains marked X: the days they had, less Sunday; XX: less Saturday too
NEW = {('X', 'DAILY'): 'CR_MON_SAT', ('X', 'CR_MON_FRI'): 'CR_MON_FRI', ('X', 'CR_SAT_SUN'): 'CR_SAT',
       ('XX', 'DAILY'): 'CR_MON_FRI', ('XX', 'CR_MON_FRI'): 'CR_MON_FRI', ('XX', 'CR_SAT_SUN'): None}
hdr, trips = read('trips.txt'); keep, gone, changed, seen = [], set(), 0, set()
for t in trips:
    m = marks.get(t['trip_short_name']) if t['route_id'].startswith('CR_') else None
    if m:
        seen.add(t['trip_short_name']); s = NEW[m, t['service_id']]
        if s is None: gone.add(t['trip_id']); continue
        changed += s != t['service_id']; t['service_id'] = s
    keep.append(t)
# ladies' specials, which the source leaves out (not open to all riders)
assert set(marks) - seen == {'97032', '97143', '98046'}, sorted(set(marks) - seen)[:9]
write('trips.txt', hdr, keep)
if gone:
    h, st = read('stop_times.txt'); write('stop_times.txt', h, [x for x in st if x['trip_id'] not in gone])
h, cal = read('calendar.txt'); d = 'monday tuesday wednesday thursday friday saturday sunday'.split()
for sid, days in (('CR_MON_SAT', '1111110'), ('CR_SAT', '0000010')):
    if any(t['service_id'] == sid for t in keep): cal.append({**cal[0], 'service_id': sid, **dict(zip(d, days))})
write('calendar.txt', h, cal)
h, cd = read('calendar_dates.txt'); have = {(x['service_id'], x['date']) for x in cd}; ids = {c['service_id'] for c in cal}
import datetime as dt
for day in HOLIDAYS:
    wd = dt.datetime.strptime(day, '%Y%m%d').weekday()
    for sid, runs in (('CR_MON_SAT', wd < 6), ('CR_SAT', wd == 5)):
        if sid in ids and runs and (sid, day) not in have: cd.append({'service_id': sid, 'date': day, 'exception_type': '2'})
write('calendar_dates.txt', h, cd)

# Gavhan: a stop on every Port line train
GAV = {'stop_id': 'GAVN', 'stop_code': 'GAVN', 'stop_name': 'Gavhan', 'stop_lat': '18.935252', 'stop_lon': '73.022235', 'location_type': '0'}
h, sr = read('stops.txt')
if not any(x['stop_id'] == 'GAVN' for x in sr):
    write('stops.txt', h, sr + [GAV])
    sheet = {t['number']: dict(t['stops'])['GAVHAN'] for tb in json.load(open(os.path.join(SRC, 'data/timetables/parsed/cr_port.json')))['tables']
             for t in tb['trains'] if 'GAVHAN' in dict(t['stops'])}
    port = {t['trip_id']: t for t in keep if t['route_id'] == 'CR_PORT'}
    line = {}
    for x in read('shapes.txt')[1]:
        if x['shape_id'] in {t['shape_id'] for t in port.values()}:
            line.setdefault(x['shape_id'], []).append((float(x['shape_pt_lat']), float(x['shape_pt_lon']), float(x['shape_dist_traveled'])))
    gla, glo = float(GAV['stop_lat']), float(GAV['stop_lon'])
    def along(sid):  # km along the shape, and metres off it
        best = (1e9, 0); k = math.cos(math.radians(gla))
        for a, b in zip(line[sid], line[sid][1:]):
            ax, ay, bx, by = (a[1] - glo) * k, a[0] - gla, (b[1] - glo) * k, b[0] - gla
            L = (bx - ax) ** 2 + (by - ay) ** 2; u = max(0, min(1, -(ax * (bx - ax) + ay * (by - ay)) / L)) if L else 0
            best = min(best, (math.hypot(ax + u * (bx - ax), ay + u * (by - ay)) * 111195, a[2] + u * (b[2] - a[2])))
        return best
    pos = {i: along(i) for i in line}; assert max(v[0] for v in pos.values()) < 150, pos
    h, st = read('stop_times.txt'); by = {}
    for x in st: by.setdefault(x['trip_id'], []).append(x)
    for tid, t in port.items():
        m = sheet[t['trip_short_name']]; v = by[tid]; hm = f'{m // 60:02d}:{m % 60:02d}:00'
        v.append({**v[0], 'arrival_time': hm, 'departure_time': hm, 'stop_id': 'GAVN', 'shape_dist_traveled': f"{pos[t['shape_id']][1]:.3f}"})
        v.sort(key=lambda x: float(x['shape_dist_traveled']))
        assert [x['departure_time'] for x in v] == sorted(x['departure_time'] for x in v), tid
        for i, x in enumerate(v, 1): x['stop_sequence'] = str(i)
    write('stop_times.txt', h, [x for v in by.values() for x in v])
    print(f'Gavhan added to {len(port)} trains, {max(v[0] for v in pos.values()):.0f} m from the track')

stops = {s['stop_id'] for s in read('stops.txt')[1]}
tr = [{'table_name': 'stops', 'field_name': 'stop_name', 'language': l, 'translation': r[l], 'record_id': r['stop_id']}
      for r in csv.DictReader(open(os.path.join(HERE, 'mumbai_suburban_names.csv'), encoding='utf-8')) if r['stop_id'] in stops for l in ('mr', 'hi') if r[l]]
write('translations.txt', ['table_name', 'field_name', 'language', 'translation', 'record_id'], tr)
h, at = read('attributions.txt')
at.append({**{k: '' for k in h}, 'attribution_id': 'reclaim', 'organization_name': 'reclaim.city (India_GTFS): Sunday and holiday running of Central Railway trains, Gavhan station, Marathi and Hindi names',
           'is_producer': '1', 'is_operator': '0', 'is_authority': '0', 'attribution_url': 'https://github.com/reclaimchennai/India_GTFS'})
write('attributions.txt', h, at)
print(f'{len(keep)} trips; {len(marks)} Central Railway trains marked X/XX, {changed} trips moved off Sundays and holidays, {len(gone)} dropped; {len(tr)} names')
