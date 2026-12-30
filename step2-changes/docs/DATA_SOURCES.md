# Data-source register (Step 2, checked 29 Dec 2026)
Not legal advice. "Approved" here means approved for development, not for commercial launch.

## Providers
| | ThemeParks.wiki | Queue-Times | National Weather Service | OpenStreetMap |
|---|---|---|---|---|
| Data | Hours, entities, locations, live status and waits, same-day showtimes | Waits, open/closed | Forecast, alerts | Paths, geography |
| Access | REST, api.themeparks.wiki/v1 | /parks/6/queue_times.json | api.weather.gov, User-Agent header | Extract download |
| Permission | Free tier: commercial with attribution, no resale | Free with prominent linked credit | Open data, any purpose | ODbL: attribution, share-alike (verify at Step 5) |
| Update | About 1 min (per provider tool) | 5 min | Hourly polling planned | On demand |
| Limits | 300 req/min with free key | Not stated | Unpublished | n/a |
| Reliability | No accuracy guarantee; SLA only on paid business tiers | Not stated | Public service; no SLA seen | Coverage unverified |
| Retention | Not stated on pricing page; read full terms | Not stated; ask | No restriction seen | ODbL |
| Status | Approved, primary | Approved, fallback for waits | Approved | Provisional |

Rejected for now: Parks-Stats (no public API found). Disney websites and apps as an automated
source: Disney's terms restrict automated access and commercial use.

Attribution text: "Powered by ThemeParks.wiki" (https://www.themeparks.wiki) and
"Powered by Queue-Times.com" (https://queue-times.com/).
ThemeParks.wiki data must not be passed on as data (no public feed, wait API or bulk export).

## Fallbacks and freshness (proposed, tune at Step 10)
| Category | Stale after | If unavailable |
|---|---|---|
| Waits, status | 15 min | Queue-Times; then last value with time and "stale"; then "unavailable" |
| Showtimes | End of park day | "Not yet published"; visitor may enter a time, labelled as theirs |
| Hours | 24 h | "Unavailable"; no itinerary times assumed |
| Weather | 6 h | "No forecast" (always beyond 7 days) |

A closed ride reporting 0 minutes (Queue-Times) is stored as no wait, never as 0.
Providers are matched by a reviewed ID mapping table, not by names at run time.

## Findings from samples
- Magic Kingdom id: 75ea578a-adc8-4116-a54d-dccb60765ef9; Queue-Times park id: 6.
- Hours returned for 29 Dec 2026 to 28 Jan 2027 and 1-10 Mar 2027; none for Jul 2027.
- Showtimes are same-day only. At about 21:50 ET, parade and fireworks had no times listed
  (the feed reports only running or upcoming times). Capture snapshots from early morning.
- Seven Dwarfs Mine Train record had location and type, no height limit or duration.
- Attractions live: 36 (27 operating, 8 closed, 1 refurbishment). Shows: 29.
- Queue-Times sample was a stored copy from 29 Dec 03:45 UTC, so waits were not compared.

## Gaps
| Need | Proposed source | State |
|---|---|---|
| Height limits, accessibility, duration, indoor/outdoor, intensity | Hand-curated table with source URL and date | Legal review: Disney terms may also restrict manual copying for commercial use |
| Restaurant category, cuisine, price, menus | Same | Same |
| Future parade and fireworks times | Visitor or admin entry | Unresolved by any approved source |

## Open items
Read ThemeParks.wiki full terms; ask Queue-Times about commercial use, caching and retention;
legal review of Disney-related content and trademarks; verify NWS from the deployed server.
