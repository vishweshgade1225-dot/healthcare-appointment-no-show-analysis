# Verification · 29 December 2026

- Python and DuckDB agreed on 60 weekday, booking interval and SMS combinations. Five rows with negative lead times were excluded.
- Dashboard tests passed for 7 day selections × 3 SMS selections × 2 views. Both default screenshot exports were inspected.
- Snowflake worksheet P12_Appointment_Check.sql returned 110,522 bookings, 22,314 misses, 20.19% and 9,086 misses at 15+ days from the six aggregate rows. This checks arithmetic only.
- Power BI Desktop opened a test copy. After refreshing the embedded data, a live DAX query returned 110,522 bookings, 88,208 attended, 22,314 missed and a rate of 0.201896455004434. All nine visual bindings and all 60 embedded groups passed local checks. Desktop canvas layout was not visually verified. The offline review flagged optional .platform metadata for round-trip use. No Fabric deployment was tested.
- Run python src/check.py and node src/test.cjs from the project directory. Screenshots are from the interactive HTML dashboard.
