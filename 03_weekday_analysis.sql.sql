SELECT
  member_casual,
  day_of_week,
  COUNT(*) AS total_rides
FROM `steady-syntax-479119-g6.cyclistic_2025.trips_2025_final`
GROUP BY member_casual, day_of_week
ORDER BY day_of_week, member_casual;
