# Tamil Nadu

Feeds in this folder: 5. Back to the [repository README](../README.md).

## Chennai Metro (CMRL)

| | |
|---|---|
| Feed id | `chennai-metro` |
| Download | [chennai/metro-cmrl.zip](chennai/metro-cmrl.zip) (0.1 MB), mirror <https://maps.reclaim.city/gtfs/chennai-metro.zip> |
| Modes | metro |
| Agencies | Chennai Metro Rail Limited |
| Routes / stops / trips | 3 / 294 / 749 |
| Trips with a shape | 749 (34 shapes) |
| Service | 2026-01-01 to 2027-12-31 |
| Files | `agency.txt`, `calendar.txt`, `fare_attributes.txt`, `fare_rules.txt`, `feed_info.txt`, `pathways.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Source | [reclaimchennai/ChennaiGTFS, Chennai One CMRL feed](https://github.com/reclaimchennai/ChennaiGTFS/tree/chennai-one-feeds) |
| Licence | ODbL |
| sha256 | `66670912e1e42533485993795e6504bd849618e60ec05132e5ee4cb6bcd97805` |

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 4,787 -> 2,621 shape points

## Chennai Metro (CMRL), with the MRTS

| | |
|---|---|
| Feed id | `chennai-india-metro` |
| Download | [chennai/metro-india-metro.zip](chennai/metro-india-metro.zip) (0.2 MB), mirror <https://maps.reclaim.city/gtfs/chennai-india-metro.zip> |
| Modes | metro, rail |
| Agencies | Chennai Metro Rail Limited, Southern Railway |
| Routes / stops / trips | 4 / 327 / 1,267 |
| Trips with a shape | 1,267 (39 shapes) |
| Service | 2026-12-07 to 2027-12-07 |
| Files | `agency.txt`, `calendar.txt`, `fare_attributes.txt`, `fare_rules.txt`, `feed_info.txt`, `frequencies.txt`, `pathways.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `transfers.txt`, `translations.txt`, `trips.txt` |
| Source | [India Metro's network data (metro.reclaim.city): the operators' timetables, headways and fare tables, OpenStreetMap stations and track; built by metro2.0 scripts/gtfs_export.ts](https://metro.reclaim.city/) |
| Licence | ODbL (stations and track from OpenStreetMap) |
| sha256 | `ff6be66e4d16eb45b0f4b4087542702907f7632cf084f2d8b03525c94137835d` |
| GTFS-Realtime | [Alerts](https://metro.reclaim.city/rt/chennai/service_alerts.pb), [alerts status](https://metro.reclaim.city/rt/chennai/status.json) |

> Unofficial. Lines whose operator publishes departures have one trip per train; others run on the operator's headways (frequencies.txt, exact_times=0). Fares are token fares between every pair of stations.

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 5,526 -> 3,069 shape points

## Chennai MTC

| | |
|---|---|
| Feed id | `mtc` |
| Download | [chennai/mtc-bus.zip](chennai/mtc-bus.zip) (13.3 MB), mirror <https://maps.reclaim.city/gtfs/mtc.zip> |
| Modes | bus |
| Agencies | Metropolitan Transport Corporation (Chennai) |
| Routes / stops / trips | 1,117 / 5,438 / 49,953 |
| Trips with a shape | 49,953 (3,717 shapes) |
| Service | 2026-01-01 to 2027-12-31 |
| Files | `agency.txt`, `calendar.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Map | <https://maps.reclaim.city/mapsv2/> |
| Source | [MTC's own GTFS (ITS timetable) and road paths, via reclaimchennai/ChennaiGTFS](https://github.com/reclaimchennai/ChennaiGTFS/tree/chennai-one-feeds-v2) |
| Licence | none stated by the source |
| sha256 | `87cad29aa4b1c48f4a0c04c14615c7fff60b56ff0210209c565fb0584ca2f48c` |
| GTFS-Realtime | [VehiclePositions](https://maps.reclaim.city/mapsv2/rt/vehicle_positions.pb), [TripUpdates](https://maps.reclaim.city/mapsv2/rt/trip_updates.pb), [status](https://maps.reclaim.city/mapsv2/rt/status.json) |

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 860,813 -> 473,130 shape points

## Chennai suburban rail and MRTS (Southern Railway)

| | |
|---|---|
| Feed id | `chennai-suburban` |
| Download | [chennai/suburban-rail-mrts.zip](chennai/suburban-rail-mrts.zip) (0.2 MB), mirror <https://maps.reclaim.city/gtfs/chennai-suburban.zip> |
| Modes | rail |
| Agencies | Southern Railway (Chennai Suburban) |
| Routes / stops / trips | 753 / 388 / 756 |
| Trips with a shape | 756 (107 shapes) |
| Service | 2026-01-01 to 2027-12-31 |
| Files | `agency.txt`, `calendar.txt`, `feed_info.txt`, `pathways.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Source | [reclaimchennai/ChennaiGTFS, Chennai One suburban feed (stations from CUMTA, Government Open Data Licence - India)](https://github.com/reclaimchennai/ChennaiGTFS/tree/chennai-one-feeds) |
| Licence | ODbL |
| sha256 | `9cbc5e6687a4c6f183631ea582df425c957b1432f06227cdeb59a56edbdd6e47` |

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 160,847 -> 13,748 shape points

## TNSTC + SETC intercity (Tamil Nadu state transport)

| | |
|---|---|
| Feed id | `tnstc` |
| Download | [tnstc/bus.zip](tnstc/bus.zip) (4.1 MB), mirror <https://maps.reclaim.city/gtfs/tnstc.zip> |
| Modes | bus |
| Agencies | State Express Transport Corporation Tamil Nadu Ltd, Tamil Nadu State Transport Corporation (Coimbatore) Ltd, Tamil Nadu State Transport Corporation (Kumbakonam) Ltd, Tamil Nadu State Transport Corporation (Madurai) Ltd, Tamil Nadu State Transport Corporation (Salem) Ltd, Tamil Nadu State Transport Corporation (Tirunelveli) Ltd, Tamil Nadu State Transport Corporation (Villupuram) Ltd |
| Routes / stops / trips | 940 / 171 / 3,424 |
| Trips with a shape | 3,424 (1,095 shapes) |
| Service | 2026-11-21 to 2027-05-20 |
| Files | `agency.txt`, `calendar.txt`, `feed_info.txt`, `routes.txt`, `shapes.txt`, `stop_times.txt`, `stops.txt`, `trips.txt` |
| Map | <https://maps.reclaim.city/tnstc/> |
| Source | [TNSTC / SETC public booking timetables (tnstc.in OTRSOnline), built into GTFS by reclaim.city (tnstc_bus)](https://www.tnstc.in/) |
| Licence | none stated by the source |
| sha256 | `7365f06a469ae813b43563eff2aec6ad1aeaa475e67a3f555f7981707511885b` |

> Unofficial: built from the TNSTC/SETC public booking timetables; stops are towns and bus stands, times between the searched hub towns are estimates (timepoint=0).

Changes from the source (see [what we change](../README.md#what-we-change-and-why)):

- packaging: files at the zip root, GTFS reference files only
- route lines thinned to within 4 m (scripts/simplify_shapes.py): 472,333 -> 453,666 shape points
