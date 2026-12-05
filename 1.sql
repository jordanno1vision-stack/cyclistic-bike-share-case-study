SELECT
  member_casual,
  rideable_type,
  COUNT(*) AS total_rides,
  ROUND(
    COUNT(*) * 100.0 /
    SUM(COUNT(*)) OVER (PARTITION BY member_casual), 2
  ) AS percentage
FROM `steady-syntax-479119-g6.cyclistic_2025.trips_2025_final`
GROUP BY member_casual, rideable_type
ORDER BY member_casual, total_rides DESC;