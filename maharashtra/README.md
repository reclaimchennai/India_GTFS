# Maharashtra

Feeds in this folder: 8. Back to the [repository README](../README.md).

## MSRTC (Maharashtra State Road Transport Corporation)

| | |
|---|---|
| Feed id | `msrtc` |
| Download | [msrtc/bus.zip](msrtc/bus.zip) (4.4 MB), mirror <https://maps.reclaim.city/gtfs/msrtc.zip> |
| Modes | bus |
| Agencies | Maharashtra State Road Transport Corporation |
| Routes / stops / trips | 2,800 / 1,050 / 13,497 |
| Trips with a shape | 13,497 (2,890 shapes) |
| Service | 2026-11-21 to 2027-05-20 |
| Files | `agency.txt`, `calendar.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Map | <https://maps.reclaim.city/msrtc/> |
| Source | [MSRTC bus-stand timetable boards (msrtc.maharashtra.gov.in Timetable PDFs), read by OCR and built into GTFS by reclaim.city (msrtc_bus)](https://msrtc.maharashtra.gov.in/GeneralPages/Timetabel.aspx) |
| Licence | none stated by the source |
| sha256 | `21afd67b762380becaa4e74cfb35b2d88b463470ccf4bf171a138ff2e8a51d14` |

> Unofficial: read by OCR from MSRTC's published bus-stand timetable boards; stops are towns and bus stands, times after the first are estimates (timepoint=0), and an odd time or town may be misread.

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 540,806 -> 540,598 shape points

## Mumbai region bus (BEST, TMT, KDMT, VVMT)

| | |
|---|---|
| Feed id | `mumbai` |
| Download | [mumbai/bus.zip](mumbai/bus.zip) (14.2 MB), mirror <https://maps.reclaim.city/gtfs/mumbai.zip> |
| Modes | bus |
| Agencies | Kalyan Dombivali Municipal Transport, Thane Municipal Transport, Brihanmumbai Electric Supply and Transport, Vasai-Virar Municipal Transport |
| Routes / stops / trips | 1,609 / 10,279 / 99,080 |
| Trips with a shape | 98,878 (1,110 shapes) |
| Service | 2026-08-19 to 2027-02-15 |
| Files | `agency.txt`, `calendar.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Map | <https://maps.reclaim.city/mumbai/> |
| Source | [croyla/mumbai-gtfs (BLRTransit)](https://github.com/croyla/mumbai-gtfs) |
| Licence | MIT-0 |
| sha256 | `d5b4a7df54a773fa2c42709dd69153286ab326304ff26ea8e0aab8341fe6cd02` |
| GTFS-Realtime | [VehiclePositions](https://maps.reclaim.city/mumbai/rt/vehicle_positions.pb), [TripUpdates](https://maps.reclaim.city/mumbai/rt/trip_updates.pb), [status](https://maps.reclaim.city/mumbai/rt/status.json) |

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- shapes for 98878 of 99080 trips that had none: the map's road-snapped line for the route (1115 shapes)
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 488,755 -> 172,645 shape points

## Mumbai Metro (Lines 1, 2A, 2B, 3, 7) and Navi Mumbai Metro

| | |
|---|---|
| Feed id | `mumbai-india-metro` |
| Download | [mumbai/metro.zip](mumbai/metro.zip) (0.1 MB), mirror <https://maps.reclaim.city/gtfs/mumbai-india-metro.zip> |
| Modes | metro |
| Agencies | Mumbai Metro One Private Limited, Maha Mumbai Metro Operation Corporation Limited, Mumbai Metro Rail Corporation Limited, CIDCO (Navi Mumbai Metro) |
| Routes / stops / trips | 6 / 86 / 1,365 |
| Trips with a shape | 1,365 (12 shapes) |
| Service | 2026-12-04 to 2027-12-04 |
| Files | `agency.txt`, `calendar.txt`, `fare_attributes.txt`, `fare_rules.txt`, `feed_info.txt`, `frequencies.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Source | [India Metro's network data (metro.reclaim.city): the operators' timetables, headways and fare tables, OpenStreetMap stations and track; built by metro2.0 scripts/gtfs_export.ts](https://metro.reclaim.city/) |
| Licence | ODbL (stations and track from OpenStreetMap) |
| sha256 | `c8d3f9e0e502701b0580e48632bbfd061235be7ffd90c628403759249b44fa8b` |
| GTFS-Realtime | [Alerts](https://metro.reclaim.city/rt/mumbai/service_alerts.pb), [alerts status](https://metro.reclaim.city/rt/mumbai/status.json) |

> Unofficial. Lines whose operator publishes departures have one trip per train; others run on the operator's headways (frequencies.txt, exact_times=0). Fares are token fares between every pair of stations.

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only

## Mumbai suburban rail (Western, Central, Harbour, Trans-Harbour, Uran)

| | |
|---|---|
| Feed id | `mumbai-suburban` |
| Download | [mumbai/suburban-rail.zip](mumbai/suburban-rail.zip) (0.4 MB), mirror <https://maps.reclaim.city/gtfs/mumbai-suburban.zip> |
| Modes | rail |
| Agencies | Western Railway and Central Railway (Mumbai Suburban) |
| Routes / stops / trips | 9 / 123 / 3,721 |
| Trips with a shape | 3,721 (208 shapes) |
| Service | 2026-12-04 to 2027-12-04 |
| Files | `agency.txt`, `calendar.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `translations.txt`, `trips.txt` |
| Source | [Rush Hour's Mumbai timetable (railway working timetables: WR Feb 2026, Harbour Oct 2024, Trans-Harbour Jan 2024, Port line Dec 2025), via India Metro's suburban map; built by tools/suburban_gtfs.py](https://git.sr.ht/~sphericalkat/rush-hour) |
| Licence | MIT |
| sha256 | `364c152ab8d329056bbbc7c582a5d96ba8e2705dd7396aecbd8b65362170f039` |

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 138,760 -> 14,409 shape points
- feed_info.txt added (none in the source)

## Nagpur

| | |
|---|---|
| Feed id | `nagpur` |
| Download | [nagpur/bus.zip](nagpur/bus.zip) (2.9 MB), mirror <https://maps.reclaim.city/gtfs/nagpur.zip> |
| Modes | bus |
| Agencies | NMPL |
| Routes / stops / trips | 900 / 3,896 / 8,619 |
| Trips with a shape | 8,618 (895 shapes) |
| Service | 2026-11-03 to 2027-11-03 |
| Files | `agency.txt`, `calendar.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Map | <https://maps.reclaim.city/nagpur/> |
| Source | [Chalo's public scheduler (production.zophop.com), every route and stop, trips from 48 half-hourly sweeps of one Monday (Nov 2026), built into GTFS by reclaim.city](https://chalo.com/) |
| Licence | none stated by the source |
| sha256 | `935d26dddbb637551eb368c81ffbbb7e54650f39102c0ca7cc61f41beb526b3d` |
| Routes without a timetable | [nagpur/bus.routes_without_timetable.csv](nagpur/bus.routes_without_timetable.csv) (route, stops in order; not in the GTFS) |

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- 124 stops served only by those routes moved with them
- 115 routes with no timetable (one placeholder trip at midnight each) moved to routes_without_timetable.csv
- shapes.txt left out (header only, no rows)
- shapes for 8618 of 8619 trips that had none: the map's road-snapped line for the route (899 shapes)
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 107,909 -> 94,895 shape points

## Nagpur Metro (Maha Metro)

| | |
|---|---|
| Feed id | `nagpur-india-metro` |
| Download | [nagpur/metro.zip](nagpur/metro.zip) (0.1 MB), mirror <https://maps.reclaim.city/gtfs/nagpur-india-metro.zip> |
| Modes | metro |
| Agencies | Maharashtra Metro Rail Corporation Limited |
| Routes / stops / trips | 2 / 37 / 1,044 |
| Trips with a shape | 1,044 (4 shapes) |
| Service | 2026-12-04 to 2027-12-04 |
| Files | `agency.txt`, `calendar.txt`, `fare_attributes.txt`, `fare_rules.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Source | [India Metro's network data (metro.reclaim.city): the operators' timetables, headways and fare tables, OpenStreetMap stations and track; built by metro2.0 scripts/gtfs_export.ts](https://metro.reclaim.city/) |
| Licence | ODbL (stations and track from OpenStreetMap) |
| sha256 | `c711229be87f581167a17173b4959fb9c6f8bda77a5357a85d13e1797fce3f76` |

> Unofficial. Lines whose operator publishes departures have one trip per train; others run on the operator's headways (frequencies.txt, exact_times=0). Fares are token fares between every pair of stations.

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only

## Pune (PMPML)

| | |
|---|---|
| Feed id | `pune` |
| Download | [pune/bus.zip](pune/bus.zip) (3.7 MB), mirror <https://maps.reclaim.city/gtfs/pune.zip> |
| Modes | bus |
| Agencies | Pune Mahanagar Parivahan Mahamandal Limited |
| Routes / stops / trips | 689 / 7,011 / 9,738 |
| Trips with a shape | 9,738 (689 shapes) |
| Service | 2026-11-14 to 2027-05-13 |
| Files | `agency.txt`, `calendar.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Map | <https://maps.reclaim.city/pune/> |
| Source | [croyla/pmpml-gtfs](https://github.com/croyla/pmpml-gtfs) |
| Licence | MIT-0 |
| sha256 | `ab98579897126127c1abcad979120f807a115bfa4943fbac318ca62f28aa1733` |

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 281,078 -> 115,983 shape points

## Pune Metro (Maha Metro, PMRDA Line 3)

| | |
|---|---|
| Feed id | `pune-india-metro` |
| Download | [pune/metro.zip](pune/metro.zip) (0.1 MB), mirror <https://maps.reclaim.city/gtfs/pune-india-metro.zip> |
| Modes | metro |
| Agencies | Maharashtra Metro Rail Corporation Limited, Pune IT City Metro Rail (Line 3) |
| Routes / stops / trips | 3 / 44 / 1,602 |
| Trips with a shape | 1,602 (6 shapes) |
| Service | 2026-12-04 to 2027-12-04 |
| Files | `agency.txt`, `calendar.txt`, `fare_attributes.txt`, `fare_rules.txt`, `feed_info.txt`, `frequencies.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Source | [India Metro's network data (metro.reclaim.city): the operators' timetables, headways and fare tables, OpenStreetMap stations and track; built by metro2.0 scripts/gtfs_export.ts](https://metro.reclaim.city/) |
| Licence | ODbL (stations and track from OpenStreetMap) |
| sha256 | `7e7907ad4818020375d501ceeabab89a739b180a0e09261948dd804d75f497b8` |

> Unofficial. Lines whose operator publishes departures have one trip per train; others run on the operator's headways (frequencies.txt, exact_times=0). Fares are token fares between every pair of stations.

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
