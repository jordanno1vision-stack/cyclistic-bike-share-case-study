SELECT
  member_casual,
  ROUND(AVG(ride_length_minutes), 2) AS avg_ride_minutes,
  ROUND(APPROX_QUANTILES(ride_length_minutes, 100)[OFFSET(50)], 2) AS median_ride_minutes
FROM `steady-syntax-479119-g6.cyclistic_2025.trips_2025_final`
GROUP BY member_casual;