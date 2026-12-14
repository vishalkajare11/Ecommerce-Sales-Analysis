# E-commerce Sales Analysis (Power BI + Excel)

An analysis of 100,000 online orders from 2023 to 2025. I wanted to find out where an online store loses money and what it could realistically do about it.

![Executive overview](dashboard/page1_overview.png)

## The question

Revenue looks healthy at first glance, but how much of it is actually kept? Orders get returned and cancelled, discounts eat into margin, and growth has been slow. So I asked:

- How much revenue and profit is lost to returns, cancellations and discounts?
- Are some products, countries or customers responsible?
- Where should the business focus to grow profit?

## The data

One table, 100,000 rows, 16 columns: order date, customer, segment, category, product, brand, quantity, cost price, unit price, revenue, profit, discount %, order status, payment method and country.

- 19,851 customers, 15 products, 5 countries, 5 categories, 3 customer segments
- Orders from 1 Jan 2023 to 31 Dec 2025
- Order status: 84.9% delivered, 9.9% returned, 5.2% cancelled
- No missing values and no duplicate order IDs

[i downloaded the dataset from kaggle]

The data looks synthetic. Prices are nearly the same across all products, and segments and countries are split almost evenly. So I treat this as a practice project, and I've tried not to read too much into small differences.

## Assumptions

These matter, so I'm listing them up front.

1. **Unit price is the price before discount.** I checked average unit price at every discount level and it doesn't change, so I assumed the discount is applied on top.
2. **Net revenue = Revenue x (1 - Discount %).** The profit column in the data was just revenue minus cost, with no discount taken out. I calculated `NetProfit = Profit - DiscountAmount`.
3. **Only delivered orders count as real sales.** Returned and cancelled orders are shown separately as lost revenue.
4. The RFM rules (see below) are my own and not an industry standard.

## Tools

- **Power BI**: dashboard, DAX measures, date table
- **Excel**: pivot tables for yearly trend, order status, return rate, discount impact and RFM segments
- **Python (pandas)**: data checks, the net revenue columns, RFM segments, and cross-checking my Power BI numbers

## How I worked

1. Checked the data for missing values, duplicates and date range.
2. Found that revenue was before discount, and built net revenue and net profit.
3. Worked through the business questions one at a time in Python, then rebuilt each answer in Power BI and made sure the totals matched.
4. Built a three-page dashboard.

My first version of the dashboard had wrong totals. It counted returned and cancelled orders as revenue and showed 100K customers when there were 19,851. I rebuilt it after checking the numbers, and that taught me more than anything else in the project.

## What I found

**1. The business is basically flat.** Net revenue from delivered orders was 4.90bn in 2023, 4.93bn in 2024 and 4.96bn in 2025. That's about 0.7% and 0.6% growth. Profit margin stayed at roughly 21% every year. Total over three years: 14.80bn revenue, 3.13bn profit.

**2. 15% of revenue never gets kept.** Returns took 1.75bn (10.0%) and cancellations 0.91bn (5.2%). Together that's 2.65bn, or 15.2% of net revenue.

**3. Discounts cut margin but don't sell more.** Average quantity per order is about 5.5 at every discount level, and each level has about 14,000 orders. But margin falls from 31.0% with no discount to 7.9% at a 25% discount. Over three years, discounts on delivered orders cost about 2.11bn.

**4. Returns and cancellations are spread evenly.** Combined rate sits between 14% and 16% across every category, country, payment method, product and customer segment. No single group stands out, so I wouldn't target one product or country. Return and cancel rates move between 14.69% and 15.50% across discount levels, with no steady upward trend. I found no sign that discounted orders come back more often.

**5. Profit is not concentrated.** It takes 11 of the 15 products to reach 80% of profit. The top two (Analytics Suite and BI License) bring in 19.6% together, mostly because they get more orders. Margins are 20.9% to 21.7% for every product, so changing the product mix won't move margin much.

**6. Customers who left are worth winning back.** I grouped customers by recency, frequency and spend (RFM). The "At Risk" group has 3,663 customers who ordered often (5.6 orders on average) but haven't bought in about 317 days. They account for 3.54bn, or 24% of revenue.

**7. Not much separates segments or countries.** Average order value is 173K to 176K and margin is 21.1% to 21.4% across segments, countries and categories. July is the strongest month, about 5% above average, and February looks weak only because it has fewer days.

## What I'd suggest

- **Cap discounts at around 10%.** Anything above that costs a lot of margin and doesn't raise quantity in this data.
- **Win back At Risk customers without discounts.** Discounts don't seem to change buying behaviour here.
- **Start recording return reasons.** The data can't say why orders come back, and that's the main thing missing.

These are suggestions based on this data. I haven't tested them, and cutting discounts could affect customers in ways this data can't show.

## RFM segments

Each customer is scored 1 to 4 on how recently they ordered (R), how often (F) and how much they spent (M). Snapshot date is 1 Jan 2026, delivered orders only.

| Segment | Rule | Customers | Share of revenue |
|---|---|---|---|
| Champions | R 3-4 and F 3-4 | 6,183 | 44% |
| At Risk | R 1-2 and F 3-4 | 3,663 | 24% |
| Recent / Low frequency | R 3-4 and F 1-2 | 3,687 | 13% |
| Lost / Low value | Everything else | 6,159 | 19% |

## Dashboard pages

| Page | What it shows |
|---|---|
| Executive Overview | Net revenue, net profit, margin, AOV, customers, year-over-year table, monthly trend |
| Returns and Discount | Lost revenue by status, return rate by category and country, margin vs quantity by discount level |
| Products and Customers | Profit by product with cumulative %, RFM segments, top 10 At Risk customers |

![Returns and discount](dashboard/page2_returns_discount.png)
![Products and customers](dashboard/page3_products_customers.png)

## Limitations

- The data is most likely synthetic, so real-world patterns could look very different.
- The numbers show relationships, not causes. For example, I can't say discounts don't raise demand in general, only that they don't in this dataset.
- There's no information on return reasons, shipping costs, or customer acquisition cost.
- The repeat customer rate (93.7%) is unusually high, which is another sign the data isn't real.
- RFM is calculated on the full 2023-2025 period, so the Year filter doesn't change it.

## Files

```
dashboard/   Power BI file, page screenshots, PDF export
excel/       Pivot tables and summaries
data/        Cleaned data and RFM segments
python/      Analysis script
```

To open the dashboard you need Power BI Desktop (free, Windows only).

## About me

[Vishal Maruti Kajare] | [https://www.linkedin.com/in/vishal-kajare-30558141b?utm_source=share_via&utm_content=profile&utm_medium=member_android] | [vishalkajare02@gmail.com]
