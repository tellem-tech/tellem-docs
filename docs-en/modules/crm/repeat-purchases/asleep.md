---
description: "Find customers who stopped ordering, remind them of a familiar item, and check whether they came back."
---

# Bring back dormant buyers { #asleep }

## 1. Find customers who stopped ordering { #diagnose }

Open **Analytics → Repeat orders** and select a location. Under **“Who to remind”**, click the count next to **“Asleep”**. The list shows customers who have not ordered for twice the usual time at this location. It includes those who bought only once.

<figure markdown="span">
[![The “Who to remind” panel in the report: the Due (9) and Asleep (47) groups are highlighted.](../../../media/crm/repeat-analytics-customer-groups.png){ width="1280" height="720" loading=lazy }](../../../media/crm/repeat-analytics-customer-groups.png){ .glightbox }
<figcaption>Open «Уснул» (Asleep) in analytics. Choose the same status when you build the segment.</figcaption>
</figure>

Open **“Profile”** in a few [customer records](../clients.md#customer-record). Check when they last ordered and which products they like, and choose a reason to return.

???+ example "Watch how to open the list and check the last order"

    <figure markdown="span">
    [![Open the list of Asleep buyers, check how long it has been since their last order, and open a customer’s “Profile”. The recording shows the Russian interface.](../../../media/crm/repeat-asleep-audience.gif){ width="960" height="540" loading=lazy }](../../../media/crm/repeat-asleep-audience.gif)
    </figure>

## 2. Remind them of a familiar item { #launch }

1. Under **Analytics → Segments → Create segment**, select the same location and the **“Asleep”** repeat purchase status.
2. To write only to those who bought more than once, set **“Order count: from”** to **2**. Save the segment.
3. Open **Marketing → Mailings → Create** and choose **“Reactivate inactive customers”** as the goal. Under **“Segments”**, select your group from **“Saved”**.
4. Add a link to the item. If you offer a discount, include the expiry date of the [promo code](../promo-codes.md#promo-codes) in the message.
5. Check who can receive the message, then [schedule the mailing](index.md#prepare-campaign).

## 3. Check whether buyers came back { #review }

Under **Marketing → Mailings**, select the campaign and click **“Result”**. Once you see **“Final result”**, check **“Share of buyers”**. Compare it with a [previous mailing](index.md#read-result) for dormant buyers over the same observation window.

<figure markdown="span">
[![The purchase card shows that 20 of 125 participants bought, a 16% share of buyers.](../../../media/crm/repeat-report-buyer-share.png){ width="1280" height="720" loading=lazy }](../../../media/crm/repeat-report-buyer-share.png){ .glightbox }
<figcaption>Each customer counts once in the share of buyers, even if they placed several orders.</figcaption>
</figure>

- **A higher share bought.** Try the offer with the next group of dormant buyers.
- **The share stayed flat or fell.** Check **“Visited the store”**. If people visited but few bought, check whether the item was in stock and the discount worked.
