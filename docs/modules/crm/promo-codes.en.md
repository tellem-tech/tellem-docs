---
description: "Set up promotions, discount schedules, birthday gifts, and promo codes, and check how Tellem combines discounts."
---

<span id="_1"></span>

# Promotions and promo codes { #promotions-and-promo-codes }

Set a discount for all buyers, a personal birthday gift, or a price available with a code. Buyers see regular promotions in the catalog and enter promo codes at checkout.

Where: **Marketing → Sales** and **Marketing → Promo codes**.

<span id="_2"></span>
<span id="examples-of-settings"></span>

<span id="_3"></span>
<span id="promotion-list"></span>

<span id="_4"></span>
<span id="create-a-promotion"></span>

<span id="_5"></span>
<span id="setup-examples"></span>

<span id="_6"></span>
<span id="entire-menu-20-off-from-1200-to-1600"></span>

<span id="20-1200-1600"></span>
<span id="main-fields"></span>

<span id="_8"></span>
<span id="promotion-products"></span>

<span id="_11"></span>
<span id="save"></span>

<span id="_12"></span>

## Create a regular promotion { #promotions }

1. In **Marketing → Sales**, click “Create promotion” and choose “Regular promotion”.
2. Enter a name for buyers. With the [multilingual editor](general-settings.md) enabled, enter it for each store language.
3. In “Discount and products”, choose a [price change type](#price-types), then “Entire menu” or specific products: “Add products → Select from the list” or “From category”.
4. Set when it runs:
    - period: without an end date, the promotion is indefinite;
    - status: “Active” if the promotion starts now, or “Await” if it should start by itself on the start date;
    - hours: if the discount does not apply all day, set a [daily schedule](#schedule).
5. Check prices and conditions in the preview and click “Save”.

???+ example "Example: 20% off the entire menu from 08:00 to 12:00"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating a morning discount: entire menu, a 20% discount, the Active status, a daily schedule from 08:00 to 12:00, the preview, saving, and discounted products in the app.](../../media/crm/crm-sale-happy-hours.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-sale-happy-hours.en.gif)
    </figure>

- “From category” adds only the category's current products. “Entire menu” also includes products you add later, but supports percentage discounts only.
- The status changes according to the overall dates, sometimes with a delay. Hours do not affect it: an active promotion gives no discount outside its schedule.
- To end a promotion early, open it, choose “Finished”, and save.

<span id="fixed-price-for-individual-products"></span>

<span id="_7"></span>
<span id="price-change-type"></span>

<span id="_10"></span>

### Price change type { #price-types }

These options apply to both promotions and promo codes:

| Type | How to set the price | What to consider |
| --- | --- | --- |
| Percentage discount | Enter 1–99% | The price follows the current sale price. Individual row prices cannot be set |
| Fixed price | Enter a final price of at least 1; change individual rows if needed | It does not follow the sale price. A new shared value overwrites prices in every row |

Expand “Selected products: N” to check each product's price.

!!! warning "Check the final price"
    A fixed price is the product cost after the discount. For example, to reduce a price from RUB 500 to RUB 400, enter 400 rather than 100.

    If you enter a price above the regular one, the product sells at its regular price.

For iiko dishes, the discount applies to the dish itself; paid extras keep their full price. A fixed price refers to the dish price in the catalog and changes in the same proportion for another size.

<span id="coffee-30-off-from-0815-to-1200"></span>

<span id="30-0815-1200"></span>
<span id="desserts-30-off-after-2000"></span>

<span id="30-2000"></span>
<span id="daily-schedule"></span>

<span id="_9"></span>

### Daily schedule { #schedule }

Enable “Make this a timed promotion” and set “From” and “Until”. The schedule repeats daily within the promotion's overall period:

| Setting | When the discount applies |
| --- | --- |
| 08:15–12:00 | From 08:15; it no longer applies at 12:00 |
| Start 20:00, empty end | From 20:00 until midnight |
| 20:00–02:00 | From the evening until 02:00 the next day |

- Hours follow the time zone of the person who first enabled the schedule. The screen does not show the time zone: if the store is in another one, allow for the difference.
- An overnight promotion stops when the overall period ends: if the period ends at 00:00, the hours after midnight no longer apply.
- A weekend promotion needs no schedule: set the overall period, for example Saturday 00:00 to Monday 00:00.

<span id="what-buyers-see"></span>

<span id="_13"></span>

### Show the promotion to buyers { #show-the-promotion-to-buyers }

Buyers see the promotional price in the catalog and product card. To feature a regular promotion on the home screen, add “Upper sales banner” in [**Catalog → Design**](main-page.md#home-screen). Birthday discounts cannot be added there.

<span id="what-buyers-see_1"></span>

<span id="_14"></span>

## Birthday promotion { #birthday }

The discount covers the entire menu, including new products, and does not change regular catalog prices.

1. In **Marketing → Sales**, click “Create promotion”, choose “Birthday discount”, and click “Create discount”. If a birthday promotion already exists, even a disabled one, select it in the list and click “Edit”.
2. Enable “Promotion enabled” and set the discount amount.
3. For a discount longer than one day, enable “Several days around the birthday” and enter the number of days before and after it.
4. Check the duration and click “Save promotion”.

For example, 3 days before, the birthday, and 3 days after give 7 days. An October 15 birthday gives a period of October 12–18 inclusive.

??? example "Example: birthday discount"

    Example with demo data. The image shows the Russian interface.

    <figure markdown="span">
    [![The birthday discount form: a 10% discount, several days around the birthday turned on with 3 days before and 3 after; the line with the total of 7 discount days is highlighted, with Cancel and Save promotion at the bottom.](../../media/crm/crm-birthday-discount.en.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-birthday-discount.en.png)
    </figure>

What to know:

- Buyers must save their birthday before their period begins. If they enter it later, the discount appears only next year.
- The discount applies to every order placed on these days. The gift is given once a year, even if you delete the promotion and create a new one.
- After the first discounted order, the discount amount and dates no longer change for that buyer. Disabling or deleting the promotion stops the discount for everyone.
- Only one gift can be enabled: a discount or [points](bonus-system.md#birthday). Disable the previous one first.
- The discount does not apply to delivery and [does not add up](#combining-discounts) with other discounts.
- Days follow Coordinated Universal Time (UTC): for Moscow, the discount starts and ends at 03:00.
- For February 29 birthdays, February 28 is used in a non-leap year.

Buyers see conditions and dates in **Personal data** of their [profile](../app/account.md#birthday).

<span id="_15"></span>
<span id="create-a-promo-code"></span>

<span id="_16"></span>

## Create a promo code { #promo-codes }

For a step-by-step numerical example, see [First promo code for a new store](first-promo-code.md).

1. In **Marketing → Promo codes**, click “Create”.
2. In “About the promo code”, enter a name and “Code for customers”. Letter case matters in the code. With the multilingual editor, enter the name for each language.
3. Choose a status:
    - “Await”: the code turns on by itself on the start date;
    - “Active”: buyers can apply the code as soon as you save it, even if the start date has not arrived.
4. In “Discount and products”, choose a [percentage or fixed price](#price-types) and add at least one product.
5. In “Period and usage limits”, set the dates and [limits](#usage-limits). Without an end date, the code is indefinite.
6. Check the code, products, prices, and limits in the preview and click “Save”.

The code turns on and ends according to its dates with a delay. To stop it early, choose “Finished” and save; promo codes cannot be deleted.

<span id="code-and-limits"></span>

<span id="_17"></span>

### Code and limits { #usage-limits }

- “Maximum uses” limits all orders with the code in the store. When the limit is reached, the code becomes “Finished”.
- “Maximum uses for client” limits one buyer. A new promo code already has 1 here: clear the field if the code can be used many times.
- An empty field means no limit.

In the promo code list, “Maximum uses” shows the configured limit, and “Number of uses” shows how many times the code has been applied.

??? example "Example: limit and number of uses"

    Example with demo data. The image shows the Russian interface.

    <figure markdown="span">
    [![The promo code list: for the code DEMO10 the total limit of 50 and 3 uses are highlighted; DEMO250 has no limit and 0 uses.](../../media/crm/crm-promo-code-limits.en.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-promo-code-limits.en.png)
    </figure>

!!! warning "Cancellation does not restore a use"
    Creating an order consumes a use, and cancelling the order does not restore it. To check the price, apply the code in the application but do not confirm the order.

Buyers enter the code at [checkout](../app/checkout.md#promo-code). In CRM, an order links to its applied promo code record.

## Combining discounts { #combining-discounts }

- If several regular promotions apply to a product, the lowest price wins; percentages do not add together.
- Regular promotions do not apply to an order with a promo code: its products use the code's prices, and other products use regular prices.
- For a personal birthday discount, checkout compares the price after a regular promotion or promo code with the birthday-discounted price. The lower price applies to each item; percentages do not add together.
