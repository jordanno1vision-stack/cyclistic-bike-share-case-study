SELECT
  member_casual,
  ride_month,
  COUNT(*) AS total_rides
FROM `steady-syntax-479119-g6.cyclistic_2025.trips_2025_final`
GROUP BY member_casual, ride_month
ORDER BY ride_month, member_casual;
