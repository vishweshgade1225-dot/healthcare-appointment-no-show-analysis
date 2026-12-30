WITH dated AS (
 SELECT AppointmentDay::DATE - ScheduledDay::DATE AS days,
 strftime(AppointmentDay::DATE,'%A') AS weekday,
 CASE WHEN SMS_received=1 THEN 'Recorded' ELSE 'None' END AS sms,
 "No-show"='Yes' AS absent FROM bookings
)
SELECT CASE WHEN days=0 THEN '0 Same day' WHEN days<=3 THEN '1-3 days'
 WHEN days<=7 THEN '4-7 days' WHEN days<=14 THEN '8-14 days'
 WHEN days<=30 THEN '15-30 days' ELSE '31+ days' END AS window_label,
 weekday,sms,count(*) AS booked,sum(absent)::BIGINT AS missed
FROM dated WHERE days>=0 GROUP BY ALL ORDER BY ALL;
