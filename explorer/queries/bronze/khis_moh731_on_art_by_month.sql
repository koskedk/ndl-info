-- People on ART in bronze, month by month, on the 2023 form of MOH 731-3 (HV03-15 to HV03-28):
-- facilities reporting and the national total. Trino SQL.
-- The 2018 form's line is not in bronze; for that, and to check these totals against KHIS itself:
--   uv run python scripts/khis_compare.py compare queries/khis_api/moh731_on_art.toml
-- Run:  uv run lake-explorer sql -f queries/bronze/khis_moh731_on_art_by_month.sql --limit 100
SELECT period,
       count(DISTINCT organisation_unit_id)       AS facilities,
       cast(sum(try_cast(value AS double)) AS bigint) AS on_art
FROM bronze_khis_analytics.data_value
WHERE period >= '202401'
  AND data_element_id IN ('MznGrMiRYoI', 'OjfPFN6k49U', 'ZzqJfnuxQcr', 'RLW8RcVMQ7U', 'Mlzh8XAy7tC', 'pfpngkIkJte', 'Znoc9rhbdBM',
                          'ScPUqF0Y9iR', 'yNBvvJH1WDk', 'Z7Mhv4Iitme', 'TBxEiC0QnKh', 'zSDvIBJbXbx', 'A3tGIJeZnYy', 'pZsEt5UJli5')
GROUP BY 1
ORDER BY 1;
