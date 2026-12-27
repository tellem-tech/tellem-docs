---
description: "Configure the Tellem bonus program: earning and spending points, gifts, validity periods, and reminders."
---

<span id="_1"></span>

# Loyalty program { #loyalty-program }

Buyers earn points for orders and use them to pay for part of their products. One point equals one unit of the store's currency, such as ₽1 for a store using rubles.

Where: **Marketing → Bonuses**. See the [application profile](../app/account.md#addresses-and-bonus-points) for how buyers join.

<span id="defaults"></span>

<span id="_2"></span>
<span id="bonus-system-screen"></span>

<span id="_3"></span>
<span id="rule-sets"></span>

<span id="_4"></span>

## Enable and configure { #enable-and-configure }

1. Enable the loyalty program with the switch. It starts working at once under the active rules. In a new store, this is a ready-made rule set with welcome points.
2. Click “Configure” right away and check this set. While the program is off, there is no “Configure” button.
3. In “Earn rules”, set the percentage to award and the order amount it starts from. At least one condition is required.
4. In “Spend rules”, set the share of product cost payable with points. Decide whether to allow earning and spending in the same order.
5. Enable welcome points if needed. Buyers receive them when joining the program, rather than when registering in the store.
6. Click “Save rules”.

!!! warning "Do not turn the program off while orders are in progress"
    The switch stops the program immediately. While it is off, completed orders earn no points, cancelled orders do not return redeemed points, and accumulated points keep expiring. Turning it back on does not correct this: you will have to change the balance manually in the [customer record](clients.md#bonuses).

To prepare different conditions, click “Create new rules”. Only one set is active: a new one remains a draft until you click “Make active” and then “Save rules”. “Delete rules” removes an inactive set immediately, without confirmation.

???+ example "Example: a new rule set"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Bonus setup: the program switch, Configure, then Create new rules, an earning condition from 0 at 5%, redemption up to 30%, 100 welcome points, Make active and Save rules; in the app profile the customer joins the program and sees 100 points.](../../media/crm/crm-bonus-setup.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-bonus-setup.gif)
    </figure>

To connect a third-party loyalty program, contact [Tellem support](https://t.me/tellem_tech_bot).

<span id="_5"></span>

## How points are calculated { #how-points-are-calculated }

Example: the products in an order cost RUB 1,000, earning is 5%, and redemption is up to 30%. The buyer can redeem up to 300 points if they have them. They redeem 300:

- if earning and spending in the same order is allowed, they receive 5% of RUB 700, which is 35 points;
- if it is not allowed, this order earns no points.

Calculation rules:

- Points are calculated from product cost including discounts and the [payment method fee](payment-providers.md), without delivery.
- If several earning conditions match, the highest percentage applies. The order amount for a condition also excludes redeemed points.
- The earned amount is rounded down and fixed when the order is created: rule changes do not affect it. Buyers receive points after order completion.
- Points that expire sooner are spent first.
- For online payments, fewer points may be redeemed so that the rest is not below the payment service minimum. If points cover the whole order, it is marked paid and no payment page opens.
- When an order is cancelled or returned, redeemed points come back and points earned for it are taken away. Restored points keep their original expiry date; if it has passed, they remain valid for another 7 days.

A buyer's balance and transactions are shown in the [customer record](clients.md#bonuses).

## Birthday points { #birthday }

In **Marketing → Bonuses → Configure**, open the active rule set, enable “Grant birthday bonuses”, enter the gift amount, and click “Save rules”.

??? example "Example: a birthday gift"

    Example with demo data. The image shows the Russian interface.

    <figure markdown="span">
    [![The birthday gift block of the active rule set: Grant birthday bonuses is on and the gift amount is 250 points; the switch and the field are highlighted.](../../media/crm/crm-birthday-gift.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-birthday-gift.png)
    </figure>

- The gift goes to a program member who saved their birthday before the day began. They can [join the program](../app/account.md#birthday) on the day itself.
- Points arrive on the birthday, sometimes with a delay. No purchase is required. They have the same validity as other awards.
- Only one gift can be enabled: points or a [discount](promo-codes.md#birthday). Disable the previous one first; points already awarded remain available.

### Compensate for a missed gift { #birthday-compensation }

A missed gift is not awarded automatically. An owner or administrator can award it manually: open **Clients → customer record → “Profile”**, click “Compensate birthday gift”, and confirm.

Points are awarded for the most recent birthday, even if it was in the previous year. Conditions:

- the buyer saved the date in advance and joined the loyalty program;
- birthday points are enabled;
- the gift for that year has not been awarded yet.

??? example "Example: compensating birthday points"

    Example with demo data: a gift of 250 points. The recording shows the Russian interface.

    <figure markdown="span">
    [![Compensating for a missed gift in a customer record: confirming the award and checking the balance of 250 points. Confirming again shows a message that the gift was not awarded.](../../media/crm/crm-birthday-compensation.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-birthday-compensation.gif)
    </figure>

<span id="expiry-and-reminders"></span>

<span id="_6"></span>

## Expiry and reminders { #expiry }

In the rule settings, enable “Limit bonus validity” and fill in “Valid for, days”.

??? example "Example: bonus validity"

    Example with demo data. The image shows the Russian interface.

    <figure markdown="span">
    [![The bonus validity block of the bonus settings window: Limit bonus validity is on and the validity is 90 days; the switch and the field are highlighted.](../../media/crm/crm-bonus-expiry.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-bonus-expiry.png)
    </figure>

- Each new award, including a manual one, lasts this many days from crediting.
- When expiry is first enabled, points already earned receive the full period, counted from saving the rules.
- Changing or disabling expiry does not alter dates on points already awarded. Enabling it again assigns dates only to points without expiry.

To warn buyers, enable “Send expiration reminders” under “Warn customers” and enter how many days ahead. A reminder arrives once per expiry date in every channel that is [available and enabled](../app/customer-notifications.md#channels) for the buyer; it may be delayed. The date in the message is in Coordinated Universal Time (UTC). Opting out of mailings does not turn the reminder off.
