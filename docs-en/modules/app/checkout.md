---
description: "Place a Tellem order: fulfillment, payment, promo codes, bonus points, order statuses, and available actions."
---

<span id="_1"></span>

# Checkout and order statuses { #checkout-and-orders }

Choose fulfillment and payment, check the total, and tap **Place Order**. The order includes the items selected in your [cart](ui-and-pages.md#cart). You need an [account](account.md) to check out.

<span id="_2"></span>

## Checkout screen { #checkout-screen }

On a phone, the sections follow one another, and **Place Order** is at the bottom of the screen. On a computer, **Your order** stands to the right of the form: the products, the costs and **Place order for …**.

<span id="_3"></span>

### Delivery method { #delivery-method }

The app selects the first suitable method in the order set by the store. Choose another if needed. The cost and delivery time, or the reason the method is unavailable, appear below its name.

| Type | What to enter |
|---|---|
| Delivery | A saved or [new address](account.md#addresses-and-bonus-points) |
| Pickup | A store location |
| CDEK or Yandex Delivery pickup point | A city or locality from the suggestions, and sometimes a country for CDEK. Then a point: you can find it by street, name, or code. You do not need a home address |
| Ozon pickup point | An address, which determines the city, then a point |
| In establishment | A location, and a table number if the store asks for it |
| Online | Nothing: there is no delivery or handover |

After you change the country, city, address, or method, select the pickup point again.

For Ozon, enter the recipient's phone number registered with Ozon. For a CDEK point outside Russia, enter the phone number with `+` and the country code.

If you open the app from a table QR code, the location and table number are filled in automatically; you can change the number. Scan the code again after two hours, after an order, or after changing the store or fulfillment method. Check the table number before you place the order.

If the method has a free delivery threshold, the amount to add appears below it.

???+ example "Example: a pickup order with payment on receipt"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Checkout in the app: placing an order for 350 RUB, pickup at the demo store, the recipient from the profile, cash on receipt, the total in the cost details; after placing the order, the thank-you screen and the order with the New status.](../../media/app/app-checkout-pickup.gif){ width="960" height="540" loading=lazy }](../../media/app/app-checkout-pickup.gif)
    </figure>

If the button says **Ordering is unavailable** instead of **Place Order**, there are two possible reasons:

- **The store is not accepting orders.** The message is at the top of the screen. Your items stay in the cart: place the order when the store opens.
- **No fulfillment method is suitable.** The reason appears below the method name. Check the address or choose another one.

If delivery cannot be calculated or pickup points do not load, tap **Retry**.

??? example "Example: ordering is unavailable"

    Example with demo data. The image shows the Russian interface.

    <figure markdown="span">
    [![The fulfillment method block: the only method, courier delivery, is highlighted with the red line saying delivery is not available in this region; the saved address and the order-unavailable button are below.](../../media/app/app-order-unavailable.png){ width="1280" height="720" loading=lazy }](../../media/app/app-order-unavailable.png)
    </figure>

<span id="_6"></span>

### Recipient { #other-sections }

Fill in the recipient details if the store asks for them. First name, last name, phone, and email are filled in from your profile.

If you are ordering for someone else, first fill in your own first and last name in your profile; otherwise the recipient's details are saved there. Do not turn on **Save for future orders**.

<span id="_4"></span>

### Payment method { #payment-method }

The app selects the first enabled method in the order set by the store. Choose another if needed.

- **On receipt** — no payment is needed in the app.
- **Online** — you pay on the provider's page [after placing the order](#confirmation-and-payment).

If the store has not enabled any payment methods, you cannot place an order. In reservation mode, this section is absent and the button says **Reserve**: the product is reserved without payment.

<span id="_5"></span>

### Promo code { #promo-code }

Enter a code and tap the round button on the right; on a computer, click **Apply** or press Enter. Codes are case-sensitive. The discount applies only to items included in the promo code and appears under **Discount**. To remove the code, tap **×**.

??? example "Example: a wrong code, DEMO250 and removing the code"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Checkout in the app: the wrong code DEMO999 shows a not-found message under the field; DEMO250 locks the field and adds a discount of −50 RUB with a total of 250 RUB in the cost details; the × clears the code and the total is 300 RUB again.](../../media/app/app-promo-code-apply.gif){ width="960" height="540" loading=lazy }](../../media/app/app-promo-code-apply.gif)
    </figure>

The first three messages appear in Russian in any interface language.

| Message below the field | Reason |
|---|---|
| **Такого промокода не существует...** (This promo code does not exist) | A typo, incorrect letter case, or the store has not turned the code on yet or has already ended it, including when the overall usage limit is exhausted |
| **К сожалению, данный промокод достиг максимального лимита по использованиям** (This promo code has reached its maximum usage limit) | The overall usage limit is exhausted |
| **К сожалению, Вы уже использовали данный промокод** (You have already used this promo code) | The per-customer limit is exhausted |
| **Promo code didn't match** | The code is valid, but none of the selected items are included |

If the code ends or reaches its limit before you place the order, the order is not created. Remove the code or enter another.

### Points, comment and total { #bonuses-and-total }

To use points from your [bonus account](account.md#addresses-and-bonus-points), choose **Spend**. The screen shows the permitted amount; 1 point equals 1 unit of the store currency, and points cannot cover delivery. If the total after redeeming points is zero, the order is marked paid immediately. Purchase points are awarded after the order is completed.

??? example "Example: spending points at checkout"

    Example with demo data; no order is placed. The recording shows the Russian interface.

    <figure markdown="span">
    [![Selecting Spend under Bonuses: 100 points reduce the total from 350 to 250 RUB.](../../media/app/app-bonus-redeem.gif){ width="960" height="540" loading=lazy }](../../media/app/app-bonus-redeem.gif)
    </figure>

Write a comment for the store under **Additional** (**Comment** on a computer). The store's additional fields, if any, are below it.

**Cost details** (**Your order** on a computer) shows discounts, redeemed points, the payment method commission, and delivery separately. The [birthday](account.md#birthday) discount does not combine with a promotion or promo code: the lower price applies to each item.

<span id="_7"></span>

## Confirmation and payment { #confirmation-and-payment }

Tap **Place Order**. The app tells you which required fields still need filling in. If product prices have changed, the order is not created: check the new total and tap **Confirm new price**.

With payment on receipt, **Thanks for your order!** opens and the order gets the **New** status.

With online payment:

1. On the **One last step: payment** screen, tap **Pay online**. While the order awaits payment, this button is also in the order card.
2. Pay on the provider's page. The payment deadline is counted from checkout. The store starts preparing the order only after payment.
3. Return to the app and check the order status. It updates when the provider confirms the payment.

If the payment page does not open, tap **Copy link** under **Pay online** and open the link in another browser.

If you leave before placing the order, the items stay in the cart, and the details you entered stay in the form while the app is open.

### If the payment fails { #payment-failed }

If the payment fails or the deadline expires, the order gets the **Payment error** or **Canceled** status. It can no longer be paid.

- With **Payment error**, tap **Cancel** to get your redeemed points back.
- To order again, tap **Repeat** and place a new order.
- If you were charged but the order is not marked paid, [contact the store](#contact-store).

<span id="_8"></span>

<span id="orders-and-statuses"></span>

## Orders and statuses { #orders }

Open **Profile → My orders**, then choose an order.

| Status | Meaning |
|---|---|
| **New** | Placed, but not yet accepted for processing |
| **Awaiting payment** | Waiting for online payment |
| **Paid** | Payment confirmed |
| **Payment error** | Payment failed or its deadline expired |
| **Pending processing** | Accepted by a manager |
| **Getting ready** | Items are being assembled |
| **In delivery** | Handed over for delivery |
| **Pending pickup** | Ready at the pickup location |
| **Completed** | Handed over to the customer |
| **Canceled** | The order or its online payment was canceled |
| **Returned** | A return has been recorded |

For CDEK and Yandex Delivery shipments, the status updates from carrier data with a delay. Arrival at a pickup point does not complete the order.

To receive messages about status changes, [connect notifications](customer-notifications.md).

Buttons in the order card:

| Button | When available | What it does |
|---|---|---|
| **Cancel** | **New**, **Pending processing**, **Awaiting payment**, **Payment error** | Cancels the order after you confirm. Redeemed points are returned to your balance |
| **Repeat** | Any status | Replaces the items in your cart with the order's items. If your cart is not empty, the app asks first. You need to check out again |
| **Pay online** | **Awaiting payment**, with online payment | Opens the provider's page |
| **Copy link** | **Awaiting payment**, with online payment | Copies the link to the provider's page |
| **Help** | Any status, if the store added contact details | Opens support contacts |

In the **My orders** list, **Repeat** is available for orders with the **Completed**, **Canceled**, **Returned**, and **Payment error** statuses.

<span id="contact-store"></span>

If you can no longer cancel the order in the app or need a refund, open **Profile → Support** and message the store, if it has added its contacts. Include the order number and ask the store about the refund procedure and timing.

!!! info "For store owners"
    Setup: [store launch checklist](../crm/getting-started.md), [ordering hours](../crm/stores-and-delivery.md#order-hours), [free delivery threshold](../crm/free-delivery.md), and [order fields](../crm/custom-fields.md). Processing and cancellation: [CRM orders](../crm/orders.md).
