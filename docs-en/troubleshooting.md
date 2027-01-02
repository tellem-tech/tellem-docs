---
description: "Find help for a Tellem problem: CRM access, missing products, unavailable checkout, payments, promo codes, and notifications."
search:
  boost: 1.5
---

# Something is not working { #troubleshooting }

## For store owners and employees { #store-owners }

| Situation | What to check |
| --- | --- |
| There is no **Open CRM** button after payment | [The subscription status in your personal account](getting-started/registration.md#personal-account): click **Refresh status** |
| You have no CRM access or forgot your password | [Signing in to the CRM](getting-started/registration.md#signing-in-to-the-crm); ask [Tellem support](https://t.me/tellem_tech_bot) for your username and password |
| No customer can place an order, and the CRM header shows **Limited access** | [Your subscription payment](getting-started/registration.md#renewal) |
| A product is missing from the app | Its [category](modules/crm/products-and-categories.md#categories), [stock, and availability in the chain](modules/crm/inventory.md#check-chain-availability) |
| Customers see **Ordering is unavailable** | [Fulfillment methods](modules/crm/stores-and-delivery.md#fulfillment-methods): at least one must be on. A chain must have the **Opened** [status](modules/crm/stores-and-delivery.md#temporary-closure) |
| Customers see **Ordering is closed** | [Ordering hours](modules/crm/stores-and-delivery.md#order-hours) |
| Money arrived, but the order status did not update | [Online payment and accepting an order](modules/crm/orders.md#online-payment), [provider notification settings](modules/crm/payment-providers.md#provider-notifications) |
| The Telegram bot does not reply | [The token, image, and length of the welcome message](getting-started/bot-setup.md#bot-does-not-reply) |
| An employee does not receive order messages | [Notification recipients, stores, and channels](modules/crm/crm-notifications.md#seller-recipients) |
| A CDEK or Yandex shipment was not created | [The status and message under Delivery information](modules/crm/delivery.md#delivery-information) |
| An iiko error occurred or an order is missing at the till | [Order checks and iiko errors](modules/crm/iiko-errors.md) |
| A mailing failed or was partially sent | [Mailing status and actions after sending](modules/crm/mass-mailings.md#results) |

## For customers { #customers }

| Situation | What to check |
| --- | --- |
| You cannot sign in | [Causes and other ways to sign in](modules/app/account.md#sign-in-problems) |
| You cannot place an order or choose fulfillment | [Fulfillment methods and the unavailability message](modules/app/checkout.md#delivery-method) |
| A promo code does not apply | [The message below the promo code field](modules/app/checkout.md#promo-code) |
| The payment page does not open | [The payment link in another browser](modules/app/checkout.md#confirmation-and-payment) |
| Payment is incomplete or the payment deadline expired | [What to do if the payment fails](modules/app/checkout.md#payment-failed) |
| The app installation option is missing | [Installation on your device](modules/app/account.md#installation) |
| VK messages are not arriving | [Message permission and connection errors](modules/app/customer-notifications.md#if-it-does-not-work) |
| You cannot enable device notifications | [Push notifications and iPhone and iPad restrictions](modules/app/customer-notifications.md#push) |

The store handles payments, cancellations, and refunds. Sign in to the app, contact the store through **Profile → Support**, if it has added its contacts, and include the order number. In screenshots, hide passwords, confirmation codes, and unnecessary personal data.
