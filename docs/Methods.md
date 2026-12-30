# Measurement notes

The source is Joni Arroba’s Medical Appointment No Shows on Kaggle. Appointment dates run from 29 April through 8 June 2016. Each of 110,527 distinct appointment IDs counts once, including repeated visits by the same person. Five rows had negative lead time. Excluding them leaves 110,522 bookings. Age and diagnoses play no role in eligibility.

Lead time uses the difference between recorded calendar dates. The appointment field does not provide a reliable visit hour. Yes in No-show counts as a miss. Divide total misses by total bookings after filtering. Share of misses instead divides by misses across all booking windows under the same filters. Empty groups have no rate.

SMS recorded corresponds to SMS_received = 1. None means flag 0. The data cannot verify when a message was delivered or read. Booking windows affect reminder eligibility and can confound comparisons. Saturday has just 39 bookings. No Sunday appointments appear. Different window widths affect count comparisons. These descriptive associations do not identify causes.

The model has one row per observed lead-time band, appointment weekday and SMS flag. Both numeric columns are additive. The report calculates rates from sums. No individual identifiers or individual rows are included.
