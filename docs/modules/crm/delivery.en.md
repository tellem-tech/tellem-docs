---
description: "Set up fulfillment methods and free delivery in Tellem, connect carriers, and manage CDEK and Yandex Delivery shipments."
---

<span id="_1"></span>

# Delivery { #delivery }

Set up order fulfillment methods: your own, such as a courier or pickup, or through CDEK, Yandex, Ozon, and Russian Post. For CDEK and Yandex Delivery, CRM creates [shipments](#shipments) and updates order statuses itself.

Open **Settings → Delivery**.

<span id="_2"></span>

## Fulfillment methods { #fulfillment-methods }

1. Click **New method → Custom delivery method**.
2. On the **General** tab, set the name, type, delivery time, and base price. The type determines [which details the customer enters](../app/checkout.md#delivery-method).
3. If the price depends on the order amount, add **From order amount → Delivery price** thresholds on the **Price** tab. The highest reached threshold applies; below all thresholds, the base price applies. For example, a courier costs ₽300 and is free from ₽2,000.
4. For the **Delivery** type, list the regions and cities you deliver to on the **Regions** tab. An empty list means delivery everywhere; an empty field in a row means any value. The restriction does not apply to other types of custom methods.
5. Save the method and [enable it in every chain that needs it](stores-and-delivery.md#fulfillment-methods): a new method is off everywhere.

???+ example "Example: a custom delivery method"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating a fulfillment method: New method, then Custom delivery method, the name, the Delivery type, time and base price, a price threshold on the Price tab; the method is turned on in the chain, and the app shows its price and time among the fulfillment methods.](../../media/crm/crm-delivery-method.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-delivery-method.en.gif)
    </figure>

Checkout starts with the first suitable method selected, so put the most popular one higher. Select a method in the list and click **Move up** or **Move down** (on a phone, use the **Actions** menu). The order is saved immediately and applies to all chains.

Built-in methods and methods used in orders cannot be deleted. Turn off a method you do not need in the chain, and customers will not see it.

## Free delivery for the customer { #free-delivery }

For each method, your own or a carrier's, you can set the product total from which delivery is free for the customer: [set the threshold](free-delivery.md). The store still pays the carrier's charge.

## Connect a carrier { #carrier-setup }

| Carrier | What the customer gets | Type | Shipments in CRM |
|---|---|---|---|
| CDEK | Delivery to the door or to a pickup point | Delivery or Pick up, depending on the tariff | Yes |
| Yandex (Across Russia) | A pickup point | Pick up | Yes |
| Ozon | A pickup point | Pick up | No |
| Russian Post | Delivery to an address | Delivery | No |

1. Click **New method** and select the carrier.
2. On the **Integration** tab, enter the carrier's details (see the tabs below). Keep passwords and keys secret and do not show them in screenshots.
3. For CDEK and Yandex with live credentials, turn off **Test mode**: it is on in a new method.
4. Set the default product weight and the box dimensions. CRM assumes that the whole order travels in one box: it adds up the product weights and uses the default weight for products without one.
5. Click **Check connection**. CRM shows the price and time of a sample delivery; no shipment is created. Repeat the check whenever you replace the credentials: on saving, CRM does not notice, for example, a wrong Yandex token, and customers would be the first to see the error.
6. Save the method and [enable it in the chains that need it](stores-and-delivery.md#fulfillment-methods).

The carrier calculates the price and delivery time, and the **Regions** tab limits delivery as it does for custom methods. For CDEK and Yandex pickup points, CRM checks the address of the point, not of the customer.

=== "CDEK"

    <span id="_3"></span>

    ### CDEK { #cdek }

    1. On the **Integration** tab, enter the **Account** and **Secure password** from your CDEK account.
    2. Select a **CDEK tariff**, for example “Посылка — склад-склад (136)” (parcel, warehouse to warehouse). Warehouse means a CDEK point; door means an address. A tariff to the door gives the Delivery type, a tariff to a pickup point gives Pick up. Tariffs to parcel lockers are not supported, and CRM does not create shipments with tariffs from parcel lockers.
    3. Enter the **Sender postal code**: it is required.
    4. For CRM to create shipments, also complete:
        - **Sender name** and **Sender phone**;
        - **Sender city**: the full city name;
        - for tariffs from a warehouse, **CDEK drop-off point**, where you hand over parcels (this is not the customer's pickup point);
        - for tariffs from a door, **Sender street address**.

    Without the details from step 4, the price is calculated, but no shipment is created after payment.

    **Delivery to pickup points in other countries.** Check in your CDEK account that your contracted tariff covers the countries you need, then add them to **Additional delivery countries** on the **General** tab. If you change **Default delivery country** (Russia at first), the previous country moves to the additional ones. To stop delivering there, remove it from the list.

=== "Yandex"

    <span id="_4"></span>

    ### Yandex { #yandex }

    1. In your Yandex Delivery account, connect your company and accept the offer ([Yandex guide](https://yandex.ru/support/delivery-profile/ru/other-day/how-to-join)). Without this, the price may be calculated, but shipments will not be created.
    2. On the **Integration** tab, enter the **API token** for Across Russia delivery. A test token works only with **Test mode** on, a live token only with it off.
    3. Select an **Origin station**: your warehouse or an acceptance point. The list appears after you enter the token.
    4. In **Packaging weight, g**, enter the weight of the empty box: CRM adds it to the product weight.

    CRM does not call a Yandex courier. If you ship from your own warehouse, configure dispatches in your Yandex account.

=== "Ozon"

    ### Ozon { #ozon }

    1. In Ozon Delivery for Business, create a delivery method and note its identifier.
    2. In the Ozon private applications section, create an application with `delivery-api.delivery`, `delivery-api.delivery-point`, and `delivery-api.order` access; copy its Client ID and Client Secret.
    3. On the **Integration** tab, enter **Client ID**, **Client secret**, and **Shipment method ID**. Create a separate method for each dispatch point.
    4. For **Check connection**, complete **Test recipient phone** (a number registered with Ozon) and **Test pickup point ID**.

    Keep in mind:

    - The customer needs a Russian phone number registered with Ozon. An order cannot be placed until the calculation succeeds.
    - Frequent checks of different numbers temporarily make the method unavailable.
    - Pickup points take time to load. Until then, customers see “Ozon pickup points are loading. Retry in a minute.”
    - If customers find no pickup points in any city, check **Shipment method ID**.
    - The price includes insurance based on the product total. Ozon's final rate at acceptance may differ from the estimate.

=== "Russian Post"

    <span id="_5"></span>

    ### Russian Post { #russian-post }

    CRM calculates the price and delivery time with Russian Post's public calculator. The customer must include a postal code in the address; otherwise nothing is calculated.

    1. Enter the **Calculation object code**, which is the shipment type in the Russian Post calculator, and the **Sender postal code**.
    2. To insure the parcel, turn on **Declared value** and select a fixed amount, the order amount, or a percentage of it. **Declared value cap** limits the insured amount. If the object code does not support declared value, CRM will not save the settings.

!!! warning "Do not change the account while deliveries are active"
    After you change the CDEK account, the Yandex token, or **Test mode**, CRM stops tracking existing shipments: their status becomes **Needs attention**. If you have already changed the settings, restore the previous ones and [check with the carrier](#delivery-information) in each affected order. A new CDEK secure password does not affect tracking.

<span id="_6"></span>

## Shipments { #shipments }

CRM creates CDEK and Yandex Delivery shipments, including shipments to CDEK pickup points outside Russia. Create Ozon and Russian Post shipments in the carrier's account and change the status of those orders manually.

- **Creation.** CRM creates a shipment as soon as the order becomes **Paid**. The customer pays nothing on receipt; you pay for delivery under your contract with the carrier.
- **Payment on receipt.** If the customer pays on receipt, or you accepted the order before it became **Paid**, no shipment is created. Create it in the carrier's account.
- **Order status.** CRM requests the shipment status at the start of each hour. When the carrier accepts the parcel, the order becomes **In delivery**, and after delivery to the customer it becomes **Completed**. Arrival at a pickup point does not change the status. If you have already set **Pending pickup**, the order keeps it until delivery.
- **Cancellation.** Canceling an order does not cancel its shipment: cancel it in the carrier's account. Manage waybills, labels, and parcel collection there too.

Checks stop when the parcel is delivered, not delivered, canceled, or needs attention, and when the order becomes **Completed**, **Canceled**, **Returned**, or **Payment error**.

<span id="_7"></span>

### Delivery information { #delivery-information }

The shipment status and tracking number are in the order details, in the **Delivery information** section.

| Shipment status | Meaning and action |
|---|---|
| Not created | Wait until the order is **Paid** or, if the customer pays on receipt, create the shipment with the carrier. For a paid order, click **Create shipment** |
| Queued, Registration in progress | CRM is creating the shipment. Wait |
| Registered | The carrier is waiting for the parcel. Prepare it and hand it over |
| In transit | The carrier accepted the parcel. The order will be completed after delivery |
| Delivered | The order is completed |
| Awaiting clarification | The carrier did not respond or sent an unknown status. Request the status or wait for the hourly check |
| Needs attention | The carrier rejected the shipment, details are missing, or the account was changed in the settings. The reason is under **Diagnostic message** |
| Not delivered, Canceled | Investigate in the carrier's account and handle the order manually: it will not be completed automatically |

**Create shipment** and messages about other failures are under **Technical delivery details**. To request the status, click **Check with carrier** there and, a few seconds later, **Refresh displayed data**. This does not create a second shipment.

If the status is **Needs attention**, fix the cause and click **Retry after correction**. When this button is missing, the carrier may already have received the shipment: fix the cause and request the status.

Common causes under **Diagnostic message** (CRM shows the first two quoted messages in Russian):

- “Завершите подключение компании и принятие оферты в кабинете Яндекс Доставки” (complete the company connection and accept the offer in your Yandex Delivery account): the Yandex setup is not finished;
- for CDEK, the sender's name, phone, drop-off point, or address is missing, or the order has no recipient details;
- “Настройки отправления изменены перед регистрацией; проверьте их и повторите после исправления” (shipment settings changed before registration; check them and retry): the fulfillment method or account was changed while the shipment was waiting to be created;
- “Shipment account or environment changed; restore the original settings”: the account, token, or **Test mode** was changed. Restore the previous settings and request the status.
