---
description: "Find customers who bought once, choose when to remind them and check whether they came back."
---

# Get customers to place a second order { #second-order }

## 1. Find customers who bought once { #diagnose }

Open **Analytics → Repeat orders** and select the location. In **“Repeat purchase funnel”**, see how many buyers went on to place a second order. Click **“No order #2 yet”** to open the list of customers who may need a reminder.

<figure markdown="span">
[![The funnel with the link to 63 buyers who have yet to reorder highlighted, and the reorder timing panel: after order 1, remind on day 9.](../../../media/crm/repeat-analytics-second-order.png){ width="1280" height="720" loading=lazy }](../../../media/crm/repeat-analytics-second-order.png){ .glightbox }
<figcaption>In the Russian interface, «Не сделали 2-й заказ» opens the list. The panel next to the funnel suggests when to remind them.</figcaption>
</figure>

In **“When customers buy again”**, find **“After order #1”**: CRM suggests a reminder day.

If CRM says that there are too few repeat purchases, click the **“2 or more orders”** number in the funnel. Open the orders of several customers and see how many days passed before they returned.

???+ example "How to find buyers who may need a reminder"

    <figure markdown="span">
    [![From the repeat purchase funnel, go to the suggested reminder day and open the list of customers without a second order. The recording shows the Russian interface.](../../../media/crm/repeat-second-order.gif){ width="960" height="540" loading=lazy }](../../../media/crm/repeat-second-order.gif)
    </figure>

## 2. Send a product reminder { #launch }

1. Under **Analytics → Segments → Create segment**, select the same location.
2. Set both **“Order count: from”** and **“to”** to **1**.
3. In **“Days since last order”**, set a range that starts on the reminder day. For example, if CRM suggests day 9, enter 9 to 15. Save the segment.
4. [Create a mailing](index.md#prepare-campaign): choose the segment under **“Saved”** and the goal **“Increase purchase frequency”**.
5. Suggest an item in stock, include its link, and schedule the mailing.

## 3. Check who came back { #review }

Under **Marketing → Mailings**, select the mailing and click **“Result”**. Once you see **“Final result”**, compare **“Share of buyers”** with a [previous mailing](index.md#read-result) to people who had bought once.

<figure markdown="span">
[![In the final second-order report, 24 of 100 participants bought again, a 24% share of buyers.](../../../media/crm/repeat-report-second-order.png){ width="1280" height="720" loading=lazy }](../../../media/crm/repeat-report-second-order.png){ .glightbox }
<figcaption>In the purchase card, the share who bought again appears below the bar.</figcaption>
</figure>

- **The share rose.** Repeat the reminder for the next group.
- **The share stayed flat or fell.** Next time, change only the reminder day and keep the product and channel the same. This shows whether the timing suited your buyers.
