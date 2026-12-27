---
description: "Launch a Tellem store in order: access, store, products, a test order, and preparing to open."
---

<span id="-"></span>

# Store launch checklist { #store-launch-checklist }

Steps 1–4 lead to your first test order with pickup and cash payment. Set up delivery, online payment, and design in step 5.

## 1. Sign-in and country { #access }

1. [Sign in to the CRM](../../getting-started/registration.md#signing-in-to-the-crm) and complete the **Welcome configuration** wizard.
2. Open **Settings → General** and check the country. You cannot change it after creating the first store or order.

## 2. Store { #store }

1. Open **Catalog → Stores**, click **Create**, and choose **Single store**.
2. Enter the name, city, and street.
3. Turn on the **Pickup** fulfillment method. If no fulfillment method is on, customers cannot place orders.
4. Save the store. Cash payment on receipt is already on.

If you have several locations, [create a store chain](stores-and-delivery.md#store-or-chain).

## 3. Products and stock { #catalog }

1. [Add a category and products](products-and-categories.md) or [import your catalog from a file](catalog-import.md). One product is enough for the test order.
2. In **Catalog → Inventory**, [set the quantity](inventory.md) at each location. Customers cannot order a product that is out of stock.

## 4. Test order { #test-order }

1. In the CRM user menu, choose **Go to app** and [sign in as a customer](../app/account.md#sign-in-and-registration).
2. In the CRM, open **Settings → Notifications** and [add your account as a recipient](crm-notifications.md#seller-recipients) of the **New order** event. Select locations: without them, messages do not arrive.
3. In the app, add a product to the cart and place an order with pickup and cash payment.
4. Check that the order notification has arrived.
5. In the CRM, open **Orders** and click the order with the **New** status. Compare the contents and total, click **Accept order**, and confirm.

For the next actions, see [Orders](orders.md).

???+ example "Example: a test order from checkout to acceptance"

    Example with demo data. The recording shows the Russian interface. The chain has several stores, so an accepted order waits for distribution in “Pending processing”.

    <figure markdown="span">
    [![A test order: in the app a blackberry matcha goes to the cart and is ordered for pickup with cash on receipt; in the CRM the New order is found under Orders, opens in the Order details panel and is accepted with Accept order; in the app, My orders shows the order as Pending processing.](../../media/crm/launch-test-order.gif){ width="960" height="540" loading=lazy }](../../media/crm/launch-test-order.gif)
    </figure>

If the app shows **Ordering is unavailable**, check that **Pickup** is on in the store and that a chain has the **Opened** status. Find other cases in [Help](../../troubleshooting.md#store-owners).

## 5. Before opening { #before-launch }

Be sure to check:

- **Fulfillment.** [Set up delivery](delivery.md) if you deliver orders, and turn it on in the store.
- **Online payment.** [Connect a payment service](payment-providers.md) and turn it on in the store after a successful test payment. Then run the [real-order check](payment-providers.md#testing): the test link does not check order status updates.
- **Opening hours.** Set up [scheduled ordering](stores-and-delivery.md#order-hours); otherwise orders are accepted around the clock.
- **Contact with the store.** Add a [support contact](general-settings.md#support) so customers can ask questions.

Optional:

- set up [the home page and app colors](main-page.md);
- connect a [Telegram bot](../../getting-started/bot-setup.md), a [VK community](vk.md), or [iiko](iiko.md);
- create your [first promo code](first-promo-code.md).
