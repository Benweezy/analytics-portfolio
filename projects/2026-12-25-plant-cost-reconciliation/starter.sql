-- A deliberately incomplete report. Find why the totals cannot be trusted.
SELECT plant, count(*) tickets, sum(tons) tons,
       sum(tons*cents_per_ton) known_cents
FROM loads JOIN rates USING (material)
GROUP BY plant ORDER BY plant;
