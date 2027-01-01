# Maharashtra

Feeds in this folder: 9. Back to the [repository README](../README.md).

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
| Modes | metro, monorail |
| Agencies | Mumbai Metro One Private Limited, Maha Mumbai Metro Operation Corporation Limited, Mumbai Metro Rail Corporation Limited, CIDCO (Navi Mumbai Metro) |
| Routes / stops / trips | 7 / 110 / 1,367 |
| Trips with a shape | 1,367 (14 shapes) |
| Service | 2026-12-07 to 2027-12-07 |
| Files | `agency.txt`, `calendar.txt`, `fare_attributes.txt`, `fare_rules.txt`, `feed_info.txt`, `frequencies.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `transfers.txt`, `translations.txt`, `trips.txt` |
| Source | [India Metro's network data (metro.reclaim.city): the operators' timetables, headways and fare tables, OpenStreetMap stations and track; built by metro2.0 scripts/gtfs_export.ts](https://metro.reclaim.city/) |
| Licence | ODbL (stations and track from OpenStreetMap) |
| sha256 | `d7ce43408c8848e1c9c0d6aaac2cd4a3b9ff8881bff2f85c489660a6ba868de1` |
| GTFS-Realtime | [Alerts](https://metro.reclaim.city/rt/mumbai/service_alerts.pb), [alerts status](https://metro.reclaim.city/rt/mumbai/status.json) |

> Unofficial. Lines whose operator publishes departures have one trip per train; others run on the operator's headways (frequencies.txt, exact_times=0). Fares are token fares between every pair of stations.

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 2,132 -> 1,207 shape points

## Mumbai suburban rail (Western, Central, Harbour, Trans-Harbour, Port)

| | |
|---|---|
| Feed id | `mumbai-suburban` |
| Download | [mumbai/suburban-rail.zip](mumbai/suburban-rail.zip) (0.9 MB), mirror <https://maps.reclaim.city/gtfs/mumbai-suburban.zip> |
| Modes | rail |
| Agencies | Central Railway, Western Railway |
| Routes / stops / trips | 8 / 124 / 3,255 |
| Trips with a shape | 3,255 (362 shapes) |
| Service | 2026-11-28 to 2027-05-31 |
| Files | `agency.txt`, `areas.txt`, `attributions.txt`, `calendar.txt`, `calendar_dates.txt`, `fare_leg_join_rules.txt`, `fare_leg_rules.txt`, `fare_media.txt`, `fare_products.txt`, `feed_info.txt`, `networks.txt`, `rider_categories.txt`, `route_networks.txt`, `routes.txt`, `shapes.txt`, `stop_areas.txt`, `stop_times.txt`, `stops.txt`, `translations.txt`, `trips.txt` |
| Source | [TracksideTransport's community feed, from the railways' public time tables (WR Sep 2026, Harbour May 2026, Central main line Oct 2024, Trans-Harbour Jan 2024, Port line Dec 2025) and OpenStreetMap; Sunday running corrected by tools/mumbai_suburban.py](https://github.com/TracksideTransport/Mumbai-Suburban-Rail-GTFS) |
| Licence | ODbL 1.0 |
| sha256 | `f9b084443986120f0289a45f504fad540f15166005be3c01fe7a19bea7c05ffc` |

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 40,751 -> 39,416 shape points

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
| Routes / stops / trips | 2 / 39 / 1,044 |
| Trips with a shape | 1,044 (4 shapes) |
| Service | 2026-12-07 to 2027-12-07 |
| Files | `agency.txt`, `calendar.txt`, `fare_attributes.txt`, `fare_rules.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `transfers.txt`, `translations.txt`, `trips.txt` |
| Source | [India Metro's network data (metro.reclaim.city): the operators' timetables, headways and fare tables, OpenStreetMap stations and track; built by metro2.0 scripts/gtfs_export.ts](https://metro.reclaim.city/) |
| Licence | ODbL (stations and track from OpenStreetMap) |
| sha256 | `8d3930aa936a0d7a15f296270caf5f65f5e4f13b1b43c748a0533d3444073248` |

> Unofficial. Lines whose operator publishes departures have one trip per train; others run on the operator's headways (frequencies.txt, exact_times=0). Fares are token fares between every pair of stations.

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 656 -> 300 shape points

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
| Agencies | Maharashtra Metro Rail Corporation Limited, Pune IT City Metro Rail Limited |
| Routes / stops / trips | 3 / 47 / 1,602 |
| Trips with a shape | 1,602 (6 shapes) |
| Service | 2026-12-07 to 2027-12-07 |
| Files | `agency.txt`, `calendar.txt`, `fare_attributes.txt`, `fare_rules.txt`, `feed_info.txt`, `frequencies.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `transfers.txt`, `translations.txt`, `trips.txt` |
| Source | [India Metro's network data (metro.reclaim.city): the operators' timetables, headways and fare tables, OpenStreetMap stations and track; built by metro2.0 scripts/gtfs_export.ts](https://metro.reclaim.city/) |
| Licence | ODbL (stations and track from OpenStreetMap) |
| sha256 | `a3d47c4055903ad53501e92b9657775f360e230363798aa1cee0b22d8a0932c1` |

> Unofficial. Lines whose operator publishes departures have one trip per train; others run on the operator's headways (frequencies.txt, exact_times=0). Fares are token fares between every pair of stations.

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 990 -> 550 shape points

## Solapur (SMT)

| | |
|---|---|
| Feed id | `solapur` |
| Download | [solapur/bus.zip](solapur/bus.zip) (0.1 MB), mirror <https://maps.reclaim.city/gtfs/solapur.zip> |
| Modes | bus |
| Agencies | Solapur Municipal Transport |
| Routes / stops / trips | 20 / 249 / 354 |
| Trips with a shape | 354 (40 shapes) |
| Service | 2026-01-01 to 2027-03-31 |
| Files | `agency.txt`, `calendar.txt`, `fare_attributes.txt`, `fare_rules.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `translations.txt`, `trips.txt` |
| Source | [Contributed by ShubhamMane45 (pull request #4), from Solapur Municipal Transport's timetable](https://github.com/reclaimchennai/India_GTFS/pull/4) |
| Licence | CC BY 4.0 as stated by the contributor, not confirmed with SMT |
| sha256 | `eca136bfdcc555a691960278c52ded4bc07f849ac790ad1469a4db6f3366178a` |

> Unofficial. All stop times are approximate (timepoint=0). Routes 16, 64, 70 and 96 have no fares. The zip in this repository is the source: update it by pull request.

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 13,773 -> 4,414 shape points

## MSRTC (Maharashtra State Road Transport Corporation)

| | |
|---|---|
| Feed id | `msrtc` |
| Download | <https://github.com/reclaimchennai/India_GTFS/releases/download/msrtc-2026.12.31/msrtc.zip> |
| Modes | bus |
| Agencies | Maharashtra State Road Transport Corporation |
| Routes / stops / trips | 49,641 / 62,416 / 61,587 |
| Trips with a shape | 36,820 (29,273 shapes) |
| Service | 2026-12-31 to 2027-06-29 |
| Files | `agency.txt`, `calendar.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `translations.txt`, `trips.txt` |
| Map | <https://maps.reclaim.city/msrtc/> |
| Source | [MSRTC's own VTS/PIS network master (msrtcvtspis.com, open, no auth), built into GTFS by reclaim.city (msrtc_bus)](https://msrtc.maharashtra.gov.in/) |
| Licence | none stated by the source |
| sha256 | `c9e2573e37f92f5321214fec699a2596d547d02e6aebb14cac0f1475f7573c07` |
| GTFS-Realtime | [VehiclePositions](https://maps.reclaim.city/msrtc/rt/vehicle_positions.pb), [TripUpdates](https://maps.reclaim.city/msrtc/rt/trip_updates.pb), [status](https://maps.reclaim.city/msrtc/rt/status.json) |

> Unofficial static network built from MSRTC's own VTS/PIS master (official routes, stands with real coordinates, real road shapes); the master has no times, so departures are carried from the timetable-OCR build where a route matches or else estimated (times after the first stop are estimates). Live buses are MSRTC's own VTS GPS, published as GTFS-Realtime VehiclePositions.

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 17,674,120 -> 17,618,360 shape points
