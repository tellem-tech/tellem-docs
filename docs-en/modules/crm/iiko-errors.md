---
description: "Investigate iiko errors in Tellem: orders at the till, access, terminal mapping, payments, products, and stop lists."
---

<span id="iiko-errors-a-managers-guide"></span>

<span id="iiko"></span>

# iiko errors: a manager's guide { #iiko-errors }

An **iiko errors** notification means that CRM did not send an order to the till or did not receive an order status, menu, or stop list from iiko. If the error concerns an order, check the till first, then resolve the cause.

## Check the order first { #first-check }

1. Under **Orders**, find the order number from the notification.
2. Ask the cashier to find this order in iiko. Compare the time, items, and total: the number at the till may differ from the CRM number.
3. Act on what you find:

| Situation | What to do |
|---|---|
| The order is at the till | Handle it at the till. After an error, CRM may no longer receive its statuses; in that case, [change them in CRM manually](orders.md#statuses-and-actions) |
| The order is not at the till | Enter it at the till manually. CRM does not send the order again, even if you correct the setting. If it was paid online, do not take payment a second time |
| The order cannot be fulfilled | Cancel it in CRM and, if it is at the till, in iiko. If it was paid online, [refund the money separately](orders.md#cancellation): CRM does not return it on cancellation |

!!! warning "Do not enter an order manually before checking the till"
    iiko may have accepted the order even if CRM reported an error. The till would then have two identical orders.

If the error concerns a menu or stop list, the notification may have no order number. Go straight to its cause.

## Open the correct connection { #open-configuration }

1. Open **Integrations → iiko** and find the card by the connection name or venue from the notification.
2. Click **Configure** and go to the required step using **Next**.
3. Correct the setting, complete the remaining steps, and click **Save**. If you close the window earlier, the changes are not saved.

??? example "What the connection card looks like"

    The screenshot shows the Russian interface.

    <figure markdown="span">
    [![The connection card Демо iiko: the status Настроена (configured), the venue Демо-магазин, and the highlighted button Настроить (Configure)](../../media/crm/crm-iiko-card.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-iiko-card.png)
    </figure>

If a section or button is missing, ask the CRM owner to make the change. Do not create a new connection if the venue is already mapped.

## A product is not linked to an iiko product { #product }

One unlinked product blocks the entire order.

1. Find the product from the notification under **Catalog → Products**. If the name is unknown, open the [error details](#history).
2. [Link the product by article code](iiko.md#link-existing-products). If the dish is not in the catalog or has sizes, [import the menu](iiko.md#import-products).
3. If the dish did not appear, check the [possible causes](iiko.md#missing-dishes).
4. Place a test order: it must reach the till with the correct items.

Correcting the catalog does not change an existing order: [check it at the till](#first-check).

If a product is linked to the wrong dish, contact [Tellem support](https://t.me/tellem_tech_bot): the link cannot be changed in CRM.

## Sizes or extras are missing or unavailable { #options }

1. [Import the menu](iiko.md#import-products). Linking by article code does not load extras. Note that the import updates prices and turns on product visibility.
2. If the extra still cannot be selected, see the reason [in the product card](iiko.md#sizes-and-extras). Ask the person responsible for the menu to correct the extra's price, availability, or limits in iiko, then repeat the import.
3. Ask the customer to check the size and extras in the cart again.

Until this is corrected, [remove the dish from sale](iiko.md#stop-selling).

If the import report shows conflicting data for one modifier, the menu was not applied and the previous data remains in effect. Usually, this extra has different data, such as its name, in different places in the iikoWeb menu. Give the report row to the person responsible for the menu, ask them to make the data identical and publish the menu, then repeat the import.

## Connection, organization, or terminal is not configured { #terminal }

CRM does not know which till should receive the order.

1. [Open the connection](#open-configuration). If there is none, [create it](iiko.md#_1) with the person responsible for the restaurant.
2. On the **Venue connections** step, select the store's [**iiko organization** and **iiko terminal**](iiko.md#terminals).
3. If the required value is missing, [check access](#connection). Do not select another terminal just to pass the step: orders would go to it.
4. Save the connection and check a test order at the venue's till.

## A payment method is not mapped { #payment }

No iiko payment method is selected for the order's payment method. This does not mean that the customer's payment failed.

1. Check the payment method and payment status in the order.
2. [Open the connection](#open-configuration), [set up this payment method](iiko.md#payments) on the **Payments** step, and save the changes. If the required iiko method is missing, ask the iiko administrator to check its availability.
3. Check the test order's payment in iiko.

For the current order, [check the till and the payment](#first-check).

## A table is missing, no tables are available, or a number is ambiguous { #table }

Possible causes: the connection has the wrong terminal, the QR code is outdated, the table was deleted, or its number is duplicated.

1. Check the venue and table in the order. Ask the floor staff to show the QR code used for the order.
2. [Check the venue's terminal](#terminal). The table must be in a dining area of this terminal.
3. Ask the iiko administrator to check that the table was not deleted and that table numbers are not duplicated.
4. [Refresh the tables and print a new code](iiko.md#qr-). If the tables section is missing, check the connection.
5. [Check the code](stores-and-delivery.md#table-qr-print) and replace the old one on the table.
6. Place a test order using the new code and check it in iiko.

## No suitable order type { #order-type }

Only **In establishment** and **Pick up** orders are sent to the till. Delivery orders are not sent, even if delivery is set up in iiko.

If the notification reports an unsupported fulfillment method, [check the order](#first-check) and do not change the method without the customer's agreement. For future orders, check the [store's fulfillment methods](stores-and-delivery.md#fulfillment-methods).

If the method is supported:

1. Check the organization on the [Venue connections step](iiko.md#terminals).
2. Ask the iiko administrator to enable an order type with the required service mode and give the connection access to it. Renaming the type is not enough.
3. Click **Configure**, go through all steps using **Next**, save the connection, and check a test order.

<span id="iiko-does-not-respond"></span>

<span id="iiko_1"></span>

<span id="iiko-refuses-the-connection"></span>

<span id="iiko_2"></span>

<span id="insufficient-permissions"></span>

<span id="_1"></span>

<span id="too-many-requests"></span>

<span id="_2"></span>

## Connection or access problems { #connection }

| Cause | Action |
|---|---|
| iiko does not respond | Check the till and its network. [Open the connection](#open-configuration) and click **Next** on the first step to repeat the check. If it still fails, tell the person responsible for iiko the time and venue |
| iiko refuses the connection | Check the [connection credentials](iiko.md#iiko_1). Check whether access was revoked. A hidden key may look empty; do not replace it with arbitrary text |
| Insufficient permissions | Ask the iiko administrator to give the connection access to the organization, menu, payments, and orders, then repeat the check |
| Too many requests | Wait a few minutes and retry once. You do not need to change the credentials or delete the connection. If the error returns, tell the person responsible for iiko when it occurred |

After recovery, check the orders that had errors at the till, and the [stop list](#stop-list). Do not send credentials to support.

## iiko could not process an order { #order }

1. [Check the order at the till](#first-check). Make sure that the till accepts ordinary orders.
2. Find the [reason in the history](#history). If it concerns a [product](#product), [terminal](#terminal), [payment](#payment), or [table](#table), correct that setting.
3. If the reason is unclear, [ask for help](#history). State whether the order is at the till and what has been done with it.

## Updates from iiko are not arriving { #callback }

The order status or stop list in CRM may differ from the till.

1. Ask the cashier for the actual order status. Until recovery, compare orders with the till.
2. [Check the stop list](#stop-list). An hourly update is not a failure: [instant updates are not connected](iiko.md#-).
3. If the error repeats, [find the record and ask for help](#history).

## The stop list did not update or availability could not be checked { #stop-list }

CRM could not get availability data from iiko. A sold-out dish is not a failure. While iiko does not respond to the availability check, customers cannot place orders.

1. Ask the cashier which dishes are unavailable: the list in CRM may be old.
2. [Refresh the stop list manually](iiko.md#setup-stop-list) once. Check the venue's last update time and compare the list with the till.
3. If the time has not changed, expand **Technical details** to see the cause. [Check access](#connection) and [ask for help](#history).

??? example "Example: the stop list did not update"

    The image shows the Russian interface with demo data.

    <figure markdown="span">
    [![The stop list window: the message that the stop list cannot be updated yet is highlighted, with the cause “No connection to the iiko API”; the last received data is below.](../../media/crm/crm-iiko-stop-list-error.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-iiko-stop-list-error.png)
    </figure>

## Another data exchange error { #other }

If the error concerns an order, [check the till](#first-check) first. Then [find the details and ask for help](#history). Do not change several settings at once.

## Find details and ask for help { #history }

1. Under **Integrations → iiko**, click **Operation history** on the connection card.
2. In the **Result** column, select **Error** and find the record by time and venue. If the menu was updated only partly, look for the **Unconfirmed** result: no notification is sent for such an import.
3. Select the record and click **Details**.
4. Give the person responsible for iiko or [Tellem support](https://t.me/tellem_tech_bot) the order number, venue, time, and error text. State whether the order is at the till and what you have already done.

If you attach a screenshot, hide passwords, keys, and unnecessary personal data.

??? example "Example: finding the error cause in the operation history"

    The recording shows the Russian interface with demo data.

    <figure markdown="span">
    [![iiko operation history: filtering by the Error result, the order creation record, its details, and the cause: the cheesecake is not linked to an iiko product.](../../media/crm/crm-iiko-error-history.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-iiko-error-history.gif)
    </figure>

## Who receives notifications { #recipients }

Add staff under **Settings → Notifications → iiko errors** and [choose their stores and channels](crm-notifications.md#seller-recipients). Without recipients, no messages are sent.
