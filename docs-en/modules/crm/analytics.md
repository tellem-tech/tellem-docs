---
description: "Review sales, repeat purchases, RFM groups, cohorts, customer sources, and report exports in Tellem."
---

<span id="_1"></span>

# Home and analytics { #home-and-analytics }

Home gathers the main metrics for a period; detailed reports are in the Analytics menu.

| What to find out | Where | Filters |
| --- | --- | --- |
| Main metrics | [Home](#home) | Period, points |
| Revenue, returning customers, products and registrations | [Analytics → Overview](#overview) | Period, points, city, delivery method |
| Who buys often and who has stopped | [Analytics → Customers](#rfm) | Points |
| Customers matching your own conditions | [Analytics → Segments](#audience-segments) | Location |
| When customers buy again | [Analytics → Repeat orders](#repeat-orders) | Period, points, city, delivery method, platform |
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

In **Analytics → Overview**, select a period and set the filters. Choose a group and click a metric card. The period and filters stay the same when you switch metrics. If your screen has no **All metrics** button, scroll to the chart or table you need.

### Find and pin a metric { #find-metric }

1. Click **All metrics** and enter part of a metric or group name. For example, type “order value” to find the average order value for new or returning customers.
2. Select a result and click **Pin**. A shortcut above the report lets you open the metric in one click.
3. To remove the shortcut, open it and click **Unpin**.

Only you can see the shortcut. It opens the metric with the current report filters.

### Metric groups { #metric-groups }

| Group | What to check |
| --- | --- |
| **Returning customers** | **Revenue map** compares revenue, buyer counts and average order value for [new and returning customers](#filters-and-calculations). Click a figure on the map for details. |
| **Customers** | How many customers placed their first order, how many registered and who has stopped buying. |
| **Sales** | [Revenue and orders by day and time](#sales-by-time), average order value and items per order. |
| **Locations and channels** | Revenue by location, delivery method and platform. |
| **Products** | Compare products by sales amount or units sold. Delivery charges, payment fees and redeemed points can make product totals differ from order revenue. |
| **Order health** | The percentage of completed orders and the number of cancellations, returns and payment errors. |

To see the customers behind a figure, open **New buyers**, **Returning customers** or **Inactive customer share** and click **View customers**.

- **Inactive customer share** shows the proportion of customers who had not bought anything in the 90 days up to the end of the period. Without filters, CRM includes all registered customers. With a filter or a single store location, it includes only customers who have placed a matching order.
- The **Registrations** list includes customers without purchases. If you select a delivery method, the list includes only buyers with matching orders. **First known attribution** shows which [tag](utm-marks.md) brought the customer to the store. “Unknown” means there is no tag.
- **Download CSV** exports data with the current filters. The file includes all pages of the customer list.

### Sales by day and time { #sales-by-time }

Select **Sales → Revenue**. Above the chart, switch between **Over time**, **By weekday** and **By time of day** (before 11:00, from 11:00 to 16:00, and from 16:00 onwards).

In **By weekday**, CRM adds up sales for all Mondays, all Tuesdays and so on. Select full weeks to compare weekdays. Otherwise, the period may include five Mondays and only four Tuesdays. Click **Download CSV** on the chart to export the selected breakdown.

???+ example "Pin revenue and export sales by weekday"

    This example uses four full weeks of demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Finding and pinning revenue in Overview, selecting the weekday breakdown and downloading a CSV file.](../../media/crm/crm-sales-breakdowns.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-sales-breakdowns.gif)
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
- Only points, city, and **“Cohort year”**, meaning the year of the first purchase, affect the table. The period, delivery method, and platform do not change it.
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
- A new customer placed their first completed order across the whole chain in the selected period. A customer who first bought before the period, even at another location, counts as returning. In the daily breakdown, each customer stays in the same group for the entire period.
- When there are few customers, numbers appear instead of percentages. “—” means that the metric cannot be calculated.
