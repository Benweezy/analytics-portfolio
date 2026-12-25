SELECT loads.ticket, loads.plant, loads.material, loads.tons
FROM loads
LEFT JOIN rates ON loads.material = rates.material
WHERE rates.cents_per_ton IS NULL
ORDER BY loads.ticket;
