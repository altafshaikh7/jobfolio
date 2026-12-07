City alias lookup was case-sensitive. It now trims surrounding whitespace and case-folds the lookup key.
Experience ranges used their last number. The feed now takes the smallest integer, preserving keyword and unknown-format behavior.
Duplicate detection compared exact strings. It now case-folds company, title, and city and keeps the first matching record.
The feed still removes duplicates before checking eligibility and normalizing the displayed city. It preserves source order.
The exporter reuses the Python feed and writes its ordered records to frontend/public/jobs.json in UTF-8.
Duplicate records can disagree on experience. The first record decides eligibility, including for titles containing “Senior”.
Distinct source city aliases can produce the same displayed company, title, and city.
The React page reads the generated JSON and filters it by title, company, and city in source order.
The frontend keeps every exported record, including eligible senior titles and display-alike listings.
Only later duplicates and ineligible jobs were excluded from the feed. Every original source record was kept.
