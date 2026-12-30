# When do patients miss appointments?

**Where should a clinic test appointment confirmations first?** In this historical Brazilian sample, bookings made 15–30 days ahead accounted for 5,661 missed visits, more than any other interval. The 31+ day group had a slightly higher rate but 2,236 fewer misses.

[Interactive dashboard](Dashboard.html) · [Power BI](07_Power_BI/Appointments.pbip) · [Cohort SQL](sql/cohorts.sql) · [Methods](docs/Methods.md)

![Missed appointment rates by lead time](screenshots/rate.png)

## How much does the denominator matter?

Across 110,522 eligible appointments, 88,208 were attended and 22,314 were missed (20.19%). Removing same-day bookings changes the question. Among the 71,959 appointments booked at least one day ahead, 20,522 were missed (28.52%).

| Booked ahead | Bookings | Missed | No-show rate |
|---|---:|---:|---:|
| Same day | 38,563 | 1,792 | 4.65% |
| 1–3 days | 14,675 | 3,359 | 22.89% |
| 4–7 days | 17,510 | 4,413 | 25.20% |
| 8–14 days | 12,025 | 3,664 | 30.47% |
| 15–30 days | 17,371 | 5,661 | 32.59% |
| 31+ days | 10,378 | 3,425 | 33.00% |

![Missed appointment counts by lead time](screenshots/volume.png)

## A practical next step

Check recent local volumes before choosing a pilot. For appointments booked 15–30 days ahead, compare usual scheduling with an optional confirmation and rescheduling offer. Randomize by patient so repeat bookings receive consistent treatment. Track missed visits per original booking, timely cancellations, slots refilled and staff minutes. Monitor access for people who cannot use SMS. These records alone cannot estimate how many visits an intervention would recover.

## Explore and reproduce

Extract the entire folder. Open Dashboard.html locally and switch between rates and counts. Filter by appointment weekday and SMS flag. Open 07_Power_BI/Appointments.pbip in Power BI Desktop and refresh the embedded aggregate snapshot. The [Snowflake query](sql/snowflake.sql) independently recomputes totals from six grouped rows without creating tables.

Download the original ZIP from [Joni Arroba, Medical Appointment No Shows, Kaggle](https://www.kaggle.com/datasets/joniarroba/noshowappointments). Keep it outside the project. From the project directory with Python and Node.js installed, close the report and run

~~~sh
python -m pip install -r requirements.txt
python src/analyze.py /path/to/archive.zip
python src/powerbi.py
node src/test.cjs
~~~

Only aggregate counts ship with the report. See [verification notes](docs/Verification.md) for test coverage.
