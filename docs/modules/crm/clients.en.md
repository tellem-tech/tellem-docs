---
description: "Find customers and review contacts, order history, bonus accounts, and birthdays in Tellem CRM."
---

<span id="_1"></span>

# Customers { #customers }

Find a buyer, contact them, or check their orders and points.

Where: **Clients**. A buyer appears in the list after using the application; you cannot create or delete their record manually.

<span id="list"></span>

<span id="_2"></span>
<span id="contact-a-customer"></span>

<span id="_3"></span>

## Find and contact a customer { #find-and-contact-a-customer }

Enter a query and press Enter. Search matches first name, last name, patronymic, Telegram username, email, and phone number; you can enter part of the number in any format. The Excel button exports the table.

To write to a customer, open their record and click “Contact” next to the name. It opens Telegram or, if the customer has no Telegram username, your email application. If both channels are available, the envelope button opens email. Use [mailings](mass-mailings.md) to message several customers.

<span id="_4"></span>

## Customer record { #customer-record }

Click a customer row to open their record. Above the tabs are the customer's segment, the number and total of completed purchases, and the days since the last one. The metrics refer to one location: if you have several, choose a “Sales area” in the summary.

- **Orders**: the customer's order history. To process an order, find it by number in [Orders](orders.md).
- **Permissions**: here you can disable delivery or pickup orders for the customer. They stop seeing all methods of that type, including carriers. “Online” and “In establishment” remain available; “Browsing the catalog” has no effect on access.
- **Contacts** on the “Profile” tab and the **Addresses** tab are read-only: the buyer changes this data in their [application profile](../app/account.md#personal-details-and-sign-in-methods).

“[username unavailable]” for Telegram means the account is linked, but its username is unknown. This label does not show whether the customer receives bot messages. A dash means Telegram is not linked.

### Purchase profile { #purchase-profile }

On the **“Profile”** tab, check **“Purchase rhythm”**: the customer buys as usual, is due for an invitation, or has not purchased for a long time. The comparison uses the usual interval of customers at the selected location, not the customer's personal schedule. With few purchases, there is no assessment.

Below it are the customer's preferences: days, time, products, and fulfillment method. They also appear once there are enough purchases.

### Campaigns { #campaigns }

Open the **“Campaigns”** tab. It shows campaigns from all locations available to you, or from one if you selected it in the summary. Select a row: **“Open campaign”** shows the settings and message, and **“Campaign result”** shows its [results](mass-mailings.md#campaign-result).

The history shows who was in the audience at launch. It does not confirm that the customer received or read the message.

??? example "Example: a customer's campaign history"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Selecting a location in a customer record, reviewing purchase rhythm and orders, and opening the original campaign from the Campaigns tab.](../../media/crm/client-profile-campaigns.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/client-profile-campaigns.en.gif)
    </figure>

### Points { #bonuses }

The “Bonuses” tab is available when the [loyalty program](bonus-system.md) is enabled. It shows the balance, next expiry, and transaction history. Buyers who have not joined the program have no balance.

To correct the balance, click “Adjust”, enter the new number of points, and save the record. The change appears in history as a manual adjustment. This changes only the balance of the Tellem loyalty program.

### Birthday { #birthday }

On the “Profile” tab, click “Edit date”, enter the day and month without a year, and save the record. For the buyer to receive a [gift](promo-codes.md#birthday), the date must be saved before the gift period begins. If you delete the date, it is not filled in again from an external service.

If a buyer did not receive their birthday points, an owner or administrator can award them there with “Compensate birthday gift”. The button appears when [birthday points](bonus-system.md#birthday) are enabled. Check the [compensation conditions](bonus-system.md#birthday-compensation) before confirming.

To select customers by purchase behavior, open [Segments](segments.md); customer metrics are in [Analytics](analytics.md#rfm).
