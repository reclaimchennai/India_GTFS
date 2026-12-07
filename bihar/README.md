# Bihar

Feeds in this folder: 3. Back to the [repository README](../README.md).

## BSRTC (Bihar State Road Transport Corporation)

| | |
|---|---|
| Feed id | `bsrtc` |
| Download | [bsrtc/bus.zip](bsrtc/bus.zip) (0.3 MB), mirror <https://maps.reclaim.city/gtfs/bsrtc.zip> |
| Modes | bus |
| Agencies | Bihar State Road Transport Corporation |
| Routes / stops / trips | 85 / 72 / 524 |
| Trips with a shape | 522 (167 shapes) |
| Service | 2026-11-28 to 2027-05-27 |
| Files | `agency.txt`, `calendar.txt`, `fare_attributes.txt`, `fare_rules.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Map | <https://maps.reclaim.city/bsrtc/> |
| Source | [BSRTC's e-ticketing site (bsrtc.bihar.gov.in, its open bus search and masters) and depot timetables (bsrtc.co.in/schedules, one PDF per depot), merged into GTFS by reclaim.city (bsrtc_bus)](https://bsrtc.bihar.gov.in/) |
| Licence | none stated by the source |
| sha256 | `551ef4bb204bd2d10d1037b4c2417f05f874a8240857c13fb1881d576e7a250f` |
| Routes without a timetable | [bsrtc/bus.routes_without_timetable.csv](bsrtc/bus.routes_without_timetable.csv) (route, stops in order; not in the GTFS) |

> Unofficial: the site's trips carry BSRTC's own times and fares; the PDF trips are origin and destination only, their arrival an estimate (timepoint=0).

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- 270 routes the source lists with no timetable (no bus scheduled) listed in routes_without_timetable.csv
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 44,823 -> 29,515 shape points

## Patna

| | |
|---|---|
| Feed id | `patna` |
| Download | [patna/bus.zip](patna/bus.zip) (0.1 MB), mirror <https://maps.reclaim.city/gtfs/patna.zip> |
| Modes | bus |
| Agencies | BSRTC, KMRL, PVT BUS PATNA |
| Routes / stops / trips | 54 / 356 / 577 |
| Trips with a shape | 500 (45 shapes) |
| Service | 2026-11-02 to 2027-11-02 |
| Files | `agency.txt`, `calendar.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Map | <https://maps.reclaim.city/patna/> |
| Source | [Chalo's public scheduler (production.zophop.com), every route and stop, trips from 48 half-hourly sweeps of one Monday (Nov 2026), built into GTFS by reclaim.city](https://chalo.com/) |
| Licence | none stated by the source |
| sha256 | `1f9a8da13072d88bbaf65f5cea57f363038a38ba6e1d9871f9cd4745d992b6c3` |
| Routes without a timetable | [patna/bus.routes_without_timetable.csv](patna/bus.routes_without_timetable.csv) (route, stops in order; not in the GTFS) |

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- 355 stops served only by those routes moved with them
- 92 routes with no timetable (one placeholder trip at midnight each) moved to routes_without_timetable.csv
- shapes.txt left out (header only, no rows)
- shapes for 500 of 577 trips that had none: the map's road-snapped line for the route (45 shapes)
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 6,251 -> 5,439 shape points

## Patna Metro (PMRCL)

| | |
|---|---|
| Feed id | `patna-india-metro` |
| Download | [patna/metro.zip](patna/metro.zip) (0.0 MB), mirror <https://maps.reclaim.city/gtfs/patna-india-metro.zip> |
| Modes | metro |
| Agencies | Patna Metro Rail Corporation Limited |
| Routes / stops / trips | 1 / 4 / 6 |
| Trips with a shape | 6 (2 shapes) |
| Service | 2026-12-07 to 2027-12-07 |
| Files | `agency.txt`, `calendar.txt`, `fare_attributes.txt`, `fare_rules.txt`, `feed_info.txt`, `frequencies.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `translations.txt`, `trips.txt` |
| Source | [India Metro's network data (metro.reclaim.city): the operators' timetables, headways and fare tables, OpenStreetMap stations and track; built by metro2.0 scripts/gtfs_export.ts](https://metro.reclaim.city/) |
| Licence | ODbL (stations and track from OpenStreetMap) |
| sha256 | `355711e415e08a85504d851a55f377ed21aec56ff9463aadb174240ba2a2a485` |

> Unofficial. Lines whose operator publishes departures have one trip per train; others run on the operator's headways (frequencies.txt, exact_times=0). Fares are token fares between every pair of stations.

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 92 -> 44 shape points
