-- Each ticket should be counted once. The runner rejects conflicting repeats.
WITH valid AS (
  SELECT DISTINCT ticket, plant, material, tons FROM loads
), priced AS (
  SELECT v.*, r.cents_per_ton FROM valid v
  LEFT JOIN rates r ON v.material=r.material
)
SELECT plant, count(*) tickets, sum(tons) tons,
       sum(CASE WHEN cents_per_ton IS NULL THEN tons ELSE 0 END) unpriced_tons,
       sum(coalesce(tons*cents_per_ton,0)) known_cents
FROM priced GROUP BY plant ORDER BY plant;
