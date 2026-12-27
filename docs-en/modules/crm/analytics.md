---
description: "Review sales, repeat purchases, RFM groups, cohorts, customer sources, and report exports in Tellem."
---

<span id="_1"></span>

# Home and analytics { #home-and-analytics }

Home gathers the main metrics for a period; detailed reports are in the Analytics menu.

| What to find out | Where | Filters |
| --- | --- | --- |
| Main metrics | [Home](#home) | Period, points |
| Sales by location, day, and time; registrations | [Analytics → Overview](#overview) | Period, points, city, order type |
| Who buys often and who has stopped | [Analytics → Customers](#rfm) | Points |
| Customers matching your own conditions | [Analytics → Segments](#audience-segments) | Location |
| When customers buy again | [Analytics → Repeat orders](#repeat-orders) | Period, points, city, order type, platform |
| Where customers came from | [Analytics → Sources](#tags) | Tag group, period |
| Warehouse stock | [Reports](#reports) | None |

If you have several locations, all of them are selected under “Points” at first: a report covers the whole chain. A filter with nothing to choose from is hidden: for example, “Points” for a store with one location.

<span id="_3"></span>

## Home { #home }

- The information button on a card shows how the metric is calculated.
- Changes are compared with the preceding period of the same length.
- **“View customers”** on the new customers card opens their list.
- **“Time to order”** shows how many customers are due for a reminder about their next purchase. Click the number to open the list. [Repeat orders](#repeat-orders) explains how CRM selects them.

<span id="_5"></span>

## Overview { #overview }

In **Analytics → Overview**, compare locations and review sales breakdowns and registrations.

- **“Inactive customer share”**: those who had not bought for 90 days by the end of the period. Without filters, the share is taken from all registered customers. With a filter, or if the store has one location, it is taken only from those who already placed an order matching the filter.
- **“Registrations”** include customers without purchases, but the order type filter keeps only buyers with such orders. **“First known attribution”** shows which [tag](utm-marks.md) brought the customer; “Unknown” means there is no tag.
- **“Download CSV”** exports data with the current filters. The customer list exports in full, not only the open page.

### Sales by day and time { #sales-by-time }

Above the revenue, select a breakdown: **“Over time”**, **“By weekday”**, or **“By time of day”** (before 11:00, from 11:00 to 16:00, and after 16:00).

The chart shows totals for the period, not averages. To compare weekdays, choose a period of full weeks; otherwise it contains more of some weekdays than others.

??? example "Example: revenue breakdowns and CSV"

    Demo data, recorded in the Russian interface.

    <figure markdown="span">
    [![Analytics → Overview: choosing a period of full weeks, the daily trend, weekday and time-of-day breakdowns, then CSV export of the selected breakdown.](../../media/crm/crm-sales-breakdowns.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-sales-breakdowns.gif)
    </figure>

## Customers and RFM { #rfm }

**Analytics → Customers** divides buyers into segments by how recently, how often, and for how much they bought. This grouping is called RFM. It covers purchases for all time, so there is no period filter here.

1. Under **“Customer segments”**, click a segment to see its customers.
2. In the customer's row, click **“Open customer”** to view their [record](clients.md#customer-record).

Customers without completed orders belong to no segment. Look for them under [Customers](clients.md).

!!! info "Why a mailing shows a different number of customers"
    This report adds up a customer's purchases across all selected locations. [Mailings](mass-mailings.md) and [saved segments](segments.md) treat each location separately and update the calculation once a day. To compare the numbers, leave only one location in the filter.

### Audience segments { #audience-segments }

To select customers by your own conditions and see how many you can contact, open **Analytics → Segments**. [Segments](segments.md) describes the steps.

## Repeat orders { #repeat-orders }

In **Analytics → Repeat orders**, select a period and leave only one location in the filter: the reminder day is not shown for several locations.

- **“Repeat purchase funnel”**: how many customers first bought at the location during the period and how many of them placed a second, third, and later orders. Click a number to open the list. Customers who first bought near the end of the period had less time to return.
- **“When customers buy again”**: the usual time to the next order and the suggested reminder day.
- **“Who to remind”**: customers by time since their last order. **“Due”** means that the usual interval for this location has passed; **“Asleep”** means that two such intervals have passed. Customers with one order are included. If there is too little data for a calculation, customers are shown separately.

The interval is based on customers of the location with a similar number of orders, not on the customer's own purchases. You can change the thresholds and the reminder day in **Settings → RFM analytics**, under **“Repeat order rhythm”**.

If fewer than 50 customers placed a second order, CRM shows only customer counts and hides shares, intervals, and the reminder day.

The [repeat-purchase guides](repeat-purchases/index.md) show what to offer customers from this report.

<span id="_4"></span>

### Cohorts { #cohorts }

**“Cohort analysis”** on the same screen shows how many customers return one, two, or more months after their first purchase. A cohort is customers who first bought in the same month.

??? example "Example: cohort table"

    Example with demo data. The image shows the Russian interface.

    <figure markdown="span">
    [![Cohort retention table: the July 2026 row is highlighted — 8 customers, 100% in M+0 and 75% (6 of 8) in M+1.](../../media/crm/crm-cohorts.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-cohorts.png)
    </figure>

- “M+0” is the month of the first purchase and is always 100%. Later months show the share of customers who bought again.
- Only points, city, and **“Cohort year”**, meaning the year of the first purchase, affect the table. The period, order type, and platform do not change it.
- The month depends on the date the order was completed, not placed.
- Cohorts cannot be selected for mailings.

<span id="_6"></span>

## Sources { #tags }

In **Analytics → Sources**, compare [first and repeat purchases by tag](utm-marks.md#effectiveness). The charts below show [invitation link assignments](utm-marks.md#tag-links), including existing customers.

<span id="_7"></span>

## Reports { #reports }

Open **Reports → Amount reports**, select «Остатки на складах» (Warehouse stock; the report name is always in Russian), and click “Download”. The Excel button on the orders, customers, products, and inventory screens exports their tables.

<span id="_2"></span>

## How metrics are calculated { #filters-and-calculations }

- A purchase is a completed order. Cancellations, returns, and orders with a payment error do not count.
- An order belongs to the day it was placed, in the CRM time zone. Correcting an old order changes the metrics of that period.
- Revenue includes delivery and payment fees. Redeemed points are deducted.
- A new customer placed their first completed order across the whole chain in the selected period. Someone who bought at another location earlier does not count as new.
- When there are few customers, numbers appear instead of percentages. “—” means that the metric cannot be calculated.
