---
description: "Set up a free delivery example in Tellem: order value threshold, condition checks, and the customer view."
---

<span id="free-delivery-to-increase-order-value"></span>

<span id="_1"></span>

# Set up free delivery { #set-up-free-delivery }

Set the amount from which the store pays for delivery instead of the customer. At checkout, customers see how much more is needed to reach the threshold.

Where: **Settings → Delivery → required fulfillment method → General**.

???+ example "Example: free delivery from ₽1,500"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Setting the free delivery threshold: for the courier method, 1500 replaces 2000 in Free delivery from and OK saves it; in the app, with ₽1,200 in products the hint asks for ₽300 more, and after the plus button (₽1,600) the note reads Free delivery and the cost details show delivery at ₽0.](../../media/crm/crm-free-delivery.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-free-delivery.en.gif)
    </figure>

<span id="set-up-the-offer"></span>

<span id="_2"></span>

## Set the threshold { #set-the-threshold }

1. In **Free delivery from**, enter an amount, for example 1500, and click **OK**. An empty field or 0 turns the condition off.
2. Check that the method is [enabled in the required chain](stores-and-delivery.md#fulfillment-methods).

Each fulfillment method, your own or a carrier's, has its own threshold. With free delivery, the store pays the carrier's charge: take it into account when you choose the amount.

How CRM applies the threshold:

- the product total is counted after discounts and with the payment method's fee, but without delivery and before bonuses are redeemed;
- the threshold takes priority over the prices on the **Price** tab;
- for [CDEK pickup points](delivery.md#cdek), the threshold applies only in the default delivery country; in other countries, the customer pays the price calculated by CDEK;
- existing orders are not recalculated when you change the threshold.

<span id="what-the-buyer-sees"></span>

<span id="_3"></span>
<span id="assess-the-results"></span>

<span id="_4"></span>

## Check in the application { #check-in-the-application }

Add products to the cart and open checkout. With a ₽1,500 threshold and ₽1,200 in products, the customer sees that ₽300 more is needed for free delivery. With ₽1,600 in products, “Free delivery” appears, and “Cost details” shows delivery at ₽0.
