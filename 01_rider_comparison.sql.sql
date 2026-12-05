SELECT
  member_casual,
  COUNT(*) AS total_rides,
  ROUND(
    COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2
  ) AS percentage
FROM `steady-syntax-479119-g6.cyclistic_2025.trips_2025_final`
GROUP BY member_casual
ORDER BY total_rides DESC;