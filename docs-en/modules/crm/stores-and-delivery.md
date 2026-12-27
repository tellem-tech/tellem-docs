---
description: "Set up Tellem stores and chains: addresses, ordering hours, fulfillment and payment methods, links, and QR codes."
---

<span id="_1"></span>

# Stores and QR codes { #stores }

Create sales locations, enable fulfillment and payment methods, then share a store link or QR code.

Open **Catalog → Stores**.

<span id="_2"></span>

## Store or chain { #store-or-chain }

1. Click **Create**; on a phone, **Actions → Create**.
2. Choose **Single store** for one location or **Store chain** for locations that share fulfillment and payment methods.
3. Fill in the details:
    - for a store, enter the name and, in the address, the city and street. The upper **City** field is optional: it is used to filter analytics;
    - add at least one store to a chain. **Add store** opens the list of existing stores; on a computer, you can also create a new one there with **Create**.
4. Enable the [fulfillment](#fulfillment-methods) and [payment methods](#payment-methods) and save.

A store's warehouse and pickup point are created with it; add products through [Inventory](inventory.md). A store can belong to several chains, but names must not repeat within one chain.

???+ example "Example: a single store"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating a store: Create, then Create store, the name, city, street and house number, turning on pickup and saving; the store appears in the list.](../../media/crm/crm-store-create.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-store-create.gif)
    </figure>

??? example "Example: a store chain"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating a chain: Create, then Create chain, the name, Add store with a store selected, turning on pickup and saving; the chain appears in the list.](../../media/crm/crm-chain-create.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-chain-create.gif)
    </figure>

## Ordering hours { #order-hours }

1. In the store or chain details, in the **Ordering hours** block, turn on **Accept orders on a schedule**. Every day gets the hours 10:00 AM–10:00 PM.
2. Check **Time zone**: it starts with your browser's time zone. For a location in another city, select its time zone.
3. Clear the days off and set **From** and **To** for working days. At least one day must stay selected.

Outside the schedule, customers see the catalog, their cart, and the opening time, but cannot place an order. Existing orders are not canceled.

- Ordering is already closed at **To**: with 10:00 AM–10:00 PM, an order cannot be placed at 10:00 PM.
- If the location works at night, set **To** earlier than **From**: Friday 6:00 PM–2:00 AM accepts orders until 2:00 AM on Saturday, even if Saturday is a day off.
- Identical **From** and **To** mean 24 hours from that time. For round-the-clock ordering, set midnight to midnight.
- The schedule has no breaks within a day and no holidays. To close for a holiday, see [below](#temporary-closure).

### Close for a holiday or temporarily { #temporary-closure }

**Store chain**

1. In the chain details, select **Temporary closed** under **State**.
2. Fill in **Retail chain closing message**. Customers see it on the home screen, in the catalog, and at checkout; without a message, they see “Ordering is unavailable”.
3. To accept orders again, change the state back to **Opened**.

A temporarily closed chain stays in the list, but its products are hidden and orders are not accepted, even within the ordering hours. To keep the catalog visible, use the schedule. The **Archived** state hides the entire chain: on their next visit, its customers move to the first open chain and can choose another one.

**Single store**

You cannot change the state of a single store. Close the day in the schedule instead:

1. Turn on the [schedule](#order-hours) and check the hours of the other days.
2. Clear the day of the week you need.
3. When that day is over, restore the previous settings: the schedule repeats every week.

<span id="_3"></span>

## Fulfillment methods { #fulfillment-methods }

Enable the required methods in **Delivery methods management**. Create missing ones under [Settings → Delivery](delivery.md).

!!! warning "Method restrictions"
    Customers cannot check out without an enabled method. **Online** is incompatible with other methods: enabling one disables the other. A chain using **Online** can contain only one store.

??? example "Example: fulfillment and payment methods"

    Example with demo data. **Online** is available only to a chain with one store, so the recording takes the second store out of the window for a moment. The recording shows the Russian interface.

    <figure markdown="span">
    [![Setting a chain's methods: Edit, turning on Online switches off pickup and courier delivery, turning pickup back on switches Online off, cash on receipt stays on, then Save and the saved message.](../../media/crm/crm-store-methods.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-store-methods.gif)
    </figure>

<span id="_4"></span>

## Payment methods { #payment-methods }

Under **Payment methods management**, enable services created in [Settings → Payments](payment-providers.md). New stores and chains have **By cash upon receipt** and **By card upon receipt** enabled. Two methods of the same type, such as two YooKassa configurations, cannot be enabled together.

<span id="qr-code-and-link"></span>

<span id="qr-"></span>

## QR code and link { #qr-links }

Select a store or chain row and click **Print QR code**. Check **Point of sale** in the print window. Print the code or click **Copy link** to share it on your website or social media. The link opens the selected store in a browser; Telegram is not required.

??? example "Example: the QR code window"

    Example with demo data. The image shows the Russian interface.

    <figure markdown="span">
    [![The QR code print window: the demo store is selected as the point of sale and the preview shows the QR code; the Print QR code and Copy link buttons are highlighted.](../../media/crm/crm-store-qr.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-store-qr.png)
    </figure>

### Table QR codes { #table-qr }

Enable the **In establishment** fulfillment method. Go to **Catalog → Stores**, select the venue, and click **Print QR code**. Check **Point of sale** in the print window.

#### With iiko { #table-qr-with-iiko }

Select a table on the floor plan or click its card. If **Set up tables** appears, click it to add the **Table** field to the **In establishment** fulfillment methods. If no tables appear, [check the terminal mapping and table setup](iiko-errors.md#table), then click **Refresh tables**.

#### Without iiko { #table-qr-without-iiko }

Enter the **Table number** and click **Generate QR code**. When you generate the first code, CRM adds the **Table** field to the **In establishment** fulfillment methods. For the next table, enter its number in the same window and generate another code.

Staff can see the number in the CRM order details and in the new-order notification if it is enabled.

#### Print and check { #table-qr-print }

Check the number in the preview, click **Print QR code**, and place the code on the corresponding table. Scan it with a phone and check the point of sale and table number [at checkout](../app/checkout.md). To return to the general code, click **QR for the entire venue**.

<span id="_5"></span>

## Deletion { #deletion }

Stores or chains with orders cannot be deleted. For an individual store, first set quantities to zero or remove the rows under [Catalog → Inventory](inventory.md). Deleting it also deletes its warehouse and pickup point.
