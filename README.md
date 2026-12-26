# Decodelabs_project2

## The problem
What does a typical order look like, how are orders changing, and where is value being lost?

## The data
1,200 orders from January 2023 to June 2025.

## What I did
1. Checked for missing values and duplicates. Blank coupon codes (309) were labelled `NO_COUPON`, assuming no coupon was used.
2. Calculated count, mean, median, quartiles, skew and correlation.
3. Looked for unusual values using two methods (IQR and Z-score).
4. Charted distributions, monthly trend and product totals.

## Key findings
- **Lost orders:** 41.4% of orders were cancelled or returned, worth about 519,674 (41.1% of order value).
- **Falling value:** January to June totals fell about 10% in 2024 and again in 2025.
- **Typical order:** the median is about 824. A few large orders pull the average up to about 1,054.
- **Unusual orders:** 8 large orders were flagged by IQR and none by Z-score. They were kept because their totals match quantity x price.

Total order value is about 1,264,762 across all order statuses.

## Recommendations
- Record why orders are cancelled or returned, and fix the most common reasons.
- Investigate which products and referral sources drove the fall.
