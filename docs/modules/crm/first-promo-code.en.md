---
description: "Create your first Tellem promo code step by step: select products, prices, and limits, then check it in the app."
---

<span id="_1"></span>

# First promo code for a new store { #first-promo-code-for-a-new-store }

In this example, a coffee shop offers DEMO250: an iced cappuccino costs RUB 250 instead of RUB 300. The discount is RUB 50 per unit.

Where: **Marketing → Promo codes**. First [create the product](products-and-categories.md#products), set its regular price, and [add stock](inventory.md#by-store).

!!! note "The code does not check that the order is the first"
    A customer limit of 1 allows one order with this code, but not necessarily the first: the buyer can apply the code later. Give buyers the code before their first purchase and state this condition in the offer.

???+ example "Example: the DEMO250 promo code"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating DEMO250: the code and the active status, one use per customer, an iced cappuccino at RUB 250 instead of RUB 300, then saving and the active code in the list.](../../media/crm/crm-first-promo-code.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-first-promo-code.en.gif)
    </figure>

<span id="1-open-the-form"></span>

<span id="1"></span>
<span id="2-set-the-code-period-and-limits"></span>

<span id="2"></span>

## 1. Set the code and limits { #1-set-the-code-and-limits }

Click “Create” and fill in the fields:

| Section | Field | Value |
| --- | --- | --- |
| About the promo code | “Promo code name” | Demo: iced cappuccino for RUB 250 |
| About the promo code | “State” | “Active” |
| About the promo code | “Code for customers” | DEMO250; letter case matters |
| Period and usage limits | “Start date” | Current date and time |
| Period and usage limits | “End date” | Empty, or the offer's end date |
| Period and usage limits | “Maximum uses” | Empty |
| Period and usage limits | “Maximum uses for client” | 1 |

“Period and usage limits” is below the products in the form. The total limit covers the whole store: with a value of 1, the code would work only once.

<span id="3-select-the-product"></span>

<span id="3"></span>
<span id="4-enter-the-discounted-price"></span>

<span id="4"></span>

## 2. Select the product and final price { #2-select-the-product-and-final-price }

1. In “Discount and products”, choose “Fixed price”.
2. Use **Add products → Select from the list** to select a product. This example uses an iced cappuccino priced at RUB 300.
3. Enter 250 in “Price with promo code” and move to another field. Check the final price of RUB 250 in the table.

For your own product, enter the price after the discount rather than the discount amount: if you enter 50, the product sells for RUB 50.

!!! note "Tell buyers what the code applies to"
    The discount applies to each unit of the selected product: two units cost RUB 100 less. The code does not apply to other products. State this alongside the offer.

<span id="5-save-and-check"></span>

<span id="5"></span>

## 3. Save and check { #3-save-and-check }

1. Check the code, status, product, price, and customer limit, then click “Save”.
2. In the application, add one unit and apply DEMO250 at [checkout](../app/checkout.md#promo-code). The price becomes RUB 250.
3. Do not confirm the order: a created order consumes a [use](promo-codes.md#usage-limits), even if it is cancelled later.

To stop the offer, open the promo code, choose “Finished”, and save. Other settings are described in [promo codes](promo-codes.md#promo-codes).
