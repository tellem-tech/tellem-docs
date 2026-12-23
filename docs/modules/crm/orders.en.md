---
description: "Check payment and order contents, allocate products, manage statuses, cancel orders, and record returns in Tellem CRM."
---

<span id="_1"></span>
<span id="list"></span>

<span id="_2"></span>

# Orders { #orders }

Find an order, check its payment and products, then move it through its statuses.

Open **Orders**. Search by order number, or select a status, store, and fulfillment method in **Filter**. Click an order to open “Order details”. On a phone, the Excel export is under **Actions**.

<span id="order-panel"></span>

<span id="_3"></span>

## Check the order { #check-the-order }

1. Check the customer and fulfillment. Read the customer's comment, if there is one.
2. In “Payment”, check the method and the online payment state. The commission and the provider's payment number are under “Technical payment details”.
3. In “Products in order”, check the products. Additional product fields appear below the product card. If [iiko](iiko.md) is connected, the dish size and extras appear below the product name.
4. In “Total”, check the amounts. “Products price” includes discounts and the payment method commission. “Total price” is the products price plus delivery minus redeemed points: for example, 680 + 300 − 150 = 830 RUB.

CDEK and Yandex Delivery orders also have “Delivery information”: see [shipment actions](delivery.md#delivery-information).

<span id="statuses-and-buttons"></span>

<span id="_4"></span>

## Statuses and actions { #statuses-and-actions }

Click an action button below the order information and confirm the transition. The available buttons depend on the status. Custom statuses and transitions cannot be added.

| Status | Action | New status |
| --- | --- | --- |
| “New”, “Awaiting payment”, “Paid” | “Accept order” | “Pending processing”, or straight to “Getting ready” |
| “Pending processing” | “Distribute products”, then “Complete distribution” | “Getting ready” |
| “Getting ready” | “Send an order” for delivery, or “Order is pending pickup” | “In delivery” or “Pending pickup” |
| “In delivery”, “Pending pickup” | “Complete order” | “Completed” |
| “Completed” | “Return order” | “Returned” |

A single store has one warehouse: after “Accept order”, the CRM distributes the products itself, and the order goes straight to “Getting ready”. A chain with one store works the same way. If the chain has several stores:

1. Click “Distribute products” and select a warehouse for each item.
2. Confirm your choice with “Manage products” in the window.
3. Click “Complete distribution”.

???+ example "Example: a pickup order from “New” to “Completed”"

    Example with demo data. The recording shows the Russian interface. The store has one warehouse, so an accepted order goes straight to “Getting ready”.

    <figure markdown="span">
    [![A pickup order: the New filter, the order details panel over the table, then Accept order, Order is pending pickup and Complete order with confirmation; the final status is Completed.](../../media/crm/crm-order-status-flow.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-order-status-flow.en.gif)
    </figure>

??? example "Example: distributing an order between warehouses"

    Example with demo data. The recording shows the Russian interface. The chain has several stores, so an accepted order waits for distribution in “Pending processing”.

    <figure markdown="span">
    [![A pickup order in the order details panel over the table: after Accept order the status is Pending processing; in the distribution window the plus button next to the Samara demo store sets 1 and nothing remains to distribute; Manage products, Complete distribution and Yes set the status to Getting ready.](../../media/crm/crm-order-stock-distribution.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-order-stock-distribution.en.gif)
    </figure>

If an “Online” order remains in “Pending processing”, it can be completed without distribution.

If the CRM created the CDEK or Yandex Delivery shipment, the status changes automatically: “In delivery” when the carrier accepts the parcel, and “Completed” when the carrier hands it over. For details, see [Shipments](delivery.md#shipments).

<span id="_5"></span>

## Online payment { #online-payment }

An order with online payment starts as “Awaiting payment”. “Payment” shows whether a payment link exists and until when it is valid. The status then changes automatically:

- “Paid” — the provider confirmed the payment;
- “Payment error” or “Canceled” — the payment failed or was canceled, or the [payment deadline](payment-providers.md#creating-a-method) expired. Which of the two statuses the order gets depends on the provider and the reason.

!!! warning "Wait for payment before accepting"
    “Accept order” is available before payment, but after acceptance the CRM stops tracking the payment and will not set “Paid”. If you have already accepted such an order, check in the provider's account that the money has arrived.

!!! warning "Payment after the order is closed"
    If the money arrives when the order already has the “Payment error” or “Canceled” status, the status does not change. Find the payment in the provider's account and refund it, or agree on a new order with the customer.

If an old order remains in “Awaiting payment confirmation”, check that the money has arrived and click “Confirm payment received”.

<span id="cancellation-and-return"></span>

<span id="_6"></span>

## Cancellation and return { #cancellation }

Before the order is completed, click “Cancel order”; after completion, click “Return order”. Distributed products return to stock. If the chain has several stores, choose where to return them in the “Return products to stocks” window and save.

Cancel orders with the “Payment error” status too: until you do, redeemed points are not returned to the customer.

Canceling an order in the CRM does not cancel it at the [iiko till](iiko.md#_3) or cancel the [carrier's shipment](delivery.md#shipments): cancel them separately.

The “Canceled” and “Returned” statuses are final and cannot be changed.

!!! warning "Refunding payment"
    The “Canceled” or “Returned” status does not refund the customer. Return the money separately: an online payment in the provider's account, other payments by the same method the customer used.

<span id="notifications"></span>

<span id="_7"></span>

Set channels and texts for customer status messages and staff notifications in [notification settings](crm-notifications.md).
