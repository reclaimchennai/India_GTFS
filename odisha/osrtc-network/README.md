# OSRTC network reference (Odisha)

Reference data, **not a GTFS feed.** OSRTC's whole intercity network as its own booking and operations backend
(dashboard.osrtc.org, the Chartr system behind osrtc.org) records it: every route with its ordered stops and
distances, every stop with a district and usually a position, the full stop-to-stop fare table, and the eight
service classes with their per-km rates.

There are **no departure times** in this source, so this is not and cannot be a scheduled GTFS feed: we do not
invent times, and we do not draw straight lines between stops to fake shapes. It is published here as a plain
reference dataset instead, beside the scheduled [`osrtc-mbs`](../osrtc-mbs) feed (the rural Mukhyamantri Bus Seva,
from OSRTC's district timetable PDFs) and the live [`osrtc`](../README.md) feed (built from the Track a Bus
tracker). Those two carry times; this carries the network, the distances and the fares behind it.

**No personal data.** Only network and fare tables are included. Nothing about drivers, conductors, bookings or
passengers is here; none was read to build it.

## Files

| File | Rows | What it is |
|---|--:|---|
| `stops.csv` | 24,589 | `stop_code`, name, lat, lon, district, state, type. 18,041 have a position; the rest have a name and district only. |
| `routes.csv` | 4,960 | One row per route direction (`…U`/`…D`). `route_id`, `base_code`, `direction`, long name, `service_class` code and label, depot, start and end stop, `length_km`, active flag. |
| `route_stops.csv` | 68,574 | The ordered stops of each route: `route_id`, `stop_sequence`, `stop_code`, cumulative km. |
| `fares.csv.gz` | 623,103 | The full stop-to-stop fare table: `route_id`, `from_stop_code`, `to_stop_code`, `fare_inr`, `distance_km`. |
| `service_classes.csv` | 8 | Each class code with its label, per-km rates (base and for the three neighbouring states), category, minimum fare, and AC / sleeper / seater flags. |

`stop_code` is OSRTC's own stop id and is the key across every file here. The base route codes match the route
numbers the [maps.reclaim.city/osrtc](https://maps.reclaim.city/osrtc/) map shows.

A crosswalk from the scheduled `osrtc-mbs` feed's stops to these official stop codes is at
[`../osrtc-mbs/bus.official_stops.csv`](../osrtc-mbs/bus.official_stops.csv): 4,243 stops matched by exact name
where both sides name exactly one stop.

## Counts

| | |
|---|--:|
| Routes (each direction) | 4,960 |
| of them, each way as one route | 2,682 |
| Network length | 233,538 km |
| Stops | 24,589 (18,041 placed) |
| Published fares | 623,103 |
| Service classes | 8 (Ordinary, Express, Deluxe, AC Deluxe, Volvo, Volvo Laxmi, AC Sleeper, AC Sleeper+) |

## Source and terms

Unofficial. OSRTC publishes no open dataset; this is a snapshot of its operator backend, read without any personal
data and republished as reference. No licence is stated by the source. Read 31 December 2026. Rebuilt by hand with
`odisha_bus/pipeline/osrtc_network_reference.py`.
