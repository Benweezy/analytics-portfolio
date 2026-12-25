SELECT ticket, COUNT(*) AS occurrences
FROM loads
GROUP BY ticket
HAVING COUNT(*) > 1
ORDER BY ticket;
