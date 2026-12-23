---
description: "Create, save, and archive audiences in Tellem analytics and understand their usage restrictions."
---

<span id="_1"></span>

# Segments { #segments }

Select customers by your own conditions and check how many you can contact. This screen does not send messages: select a saved segment in a [mailing](mass-mailings.md#create-and-send).

Where: **Analytics → Segments**. On narrow screens, the table buttons are under **“Actions”**.

<span id="_3"></span>

## Create or edit { #create-or-edit }

1. Click **“Create segment”**.
2. Enter a name and location. Only the customer's purchases at this location count, for all time.
3. Choose conditions: purchases, RFM groups, products, fulfillment, time, or source.
4. Check the customer count and click **“Create segment”**. The customer list appears on the main screen.

???+ example "Example: creating a segment"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating a segment in Analytics, Segments: the segment builder, the name, the condition of up to 30 days since the last order, the customer count and message availability, Create segment, then the segment tiles and its customer table.](../../media/crm/crm-segment-create.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-segment-create.en.gif)
    </figure>

How conditions work:

- A customer must match all selected conditions. An empty field imposes no restriction.
- A customer without the required data does not match a condition. For example, having no purchase history does not count as zero orders.
- Do not use the **“Negative feedback”** condition: its data is not collected, and any answer produces an empty audience.
- To select customers who are [due or asleep](analytics.md#repeat-orders), fill in **“Repeat purchase status”** under **“RFM and repeat purchases”**. The [repeat-purchase guides](repeat-purchases/index.md) give ready examples.

To change a segment, select it and click **“Edit conditions”**. **“Save changes”** updates the segment, **“Save as new”** creates a copy, and **“Cancel”** closes the builder without changes. If the segment was changed in another tab, save your version as new or reopen the segment.

Segments are shared: anyone with access to this section can change or archive yours.

<span id="_2"></span>

## Explore an audience { #explore-an-audience }

Select a segment to see its customers. The table also includes those you cannot contact. Contact requires mailings to be enabled and a contact in the selected channel, which the customer has not disabled in their [profile](../app/customer-notifications.md#channels). Changing the channel updates the availability estimate, not the segment.

The customer list is not fixed: when a mailing starts, CRM selects customers again, and their number may change. **“Refresh preview”** recalculates it now. RFM groups [update once a day](analytics.md#rfm).

<span id="_4"></span>

## Archive { #archive }

**“Archive”** removes a segment from “Saved”. Segments cannot be deleted. To bring one back, open the **“Archive”** tab, select the segment, click **“Restore and save”**, review the conditions, and save.

!!! warning "Check scheduled mailings"
    A mailing with an archived segment is not sent. Before archiving, select another segment in the mailing or cancel it.
