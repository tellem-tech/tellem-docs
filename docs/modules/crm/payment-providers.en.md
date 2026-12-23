---
description: "Connect and test Tellem payments, order payment methods, and configure provider credentials and notifications."
---

<span id="_1"></span>

# Payment { #payment }

Connect online payments or let customers pay on receipt.

Open **Settings → Payments**.

<span id="_2"></span>

## Creating a method { #creating-a-method }

1. Click **New service** (on a phone, **Actions**), choose a provider, and enter the credentials from its account. The name is shown to customers and must be unique. Complete the [settings for this provider](#provider-requirements).
2. Set **Commission in %** if needed. It increases product prices, but not delivery. Alfa bank has no commission.
3. Set **Payment time to live (at minutes)**: from 1 to 60. A few minutes after this deadline, an unpaid order gets the **Payment error** status. For Robokassa and Beta transfer, the deadline is essential: without it, an unpaid order may stay **Awaiting payment** until you cancel it.
4. Under **Order fields**, choose which contacts to show and which to require. For YooKassa (**UKassa** in the CRM) with **Need generate receipt** on, make email required yourself: the CRM sends no other customer contact for the receipt. For T-Bank, SBP (T-Bank), and Tochka Bank with receipts, email is always required. SBP is Russia's Faster Payments System.
5. Click **OK** and choose **Save as inactive**. **Save as active** immediately enables the service in all chains and disables other services of the same type.
6. [Test the method](#testing), then enable it in your other [chains](stores-and-delivery.md#payment-methods).

!!! warning "Secret credentials"
    Enter passwords, tokens, and secret keys only in the CRM and the provider's account. Do not include them in screenshots or support requests.

???+ example "Example: a new payment method"

    Example with demo data; the credentials in the recording are placeholders. The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating a payment method: New service, then YooKassa; the name and credentials, the commission, the order fields; OK, then Save as inactive; turning the method on in the chain and seeing it under the payment method in the app.](../../media/crm/crm-payment-method.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-payment-method.en.gif)
    </figure>

Online payments are available only for orders in rubles. For another currency, use payment on receipt.

You cannot delete **By card upon receipt**, **By cash upon receipt**, or a method used in orders.

<span id="_3"></span>

## Testing { #testing }

1. In the service settings, click **Generate test link for payment** and open the link. If a payment page appears, the provider has accepted the credentials. The test link is not associated with an order.
2. Enable the method in one [chain](stores-and-delivery.md#payment-methods) and pay for a real order for a small amount.
3. Check that you returned to the app and that the order got the [“Paid” status](orders.md#online-payment).
4. If the test payment needs to be returned, [refund it](orders.md#cancellation) separately.

If Telegram is connected to the store, customers who pay through YooKassa or SBP (Alfa bank) are taken to the Telegram bot, even if they placed the order on the website.

<span id="provider-details"></span>

<span id="_4"></span>

<span id="_5"></span>

<span id="provider-notifications"></span>

## Settings by provider { #provider-requirements }

Copy the notification addresses, which the provider uses to report payments, from the CRM without changes.

| Service | What to set up | CRM sends receipt data |
|---|---|---|
| UKassa (YooKassa) | On the **Personal account details** tab, copy **Notification URL** to your YooKassa account. Select the `payment.succeeded` and `payment.canceled` events there | If you turn on **Need generate receipt** |
| T-Bank, SBP (T-Bank) | No notification address is needed | Always |
| Alfa bank, SBP (Alfa bank) | No notification address is needed | If you turn on **Need fiscalization** |
| SBP (ArcoPay) | No notification address is needed | No, although the **VAT** and **Payment subject** fields are required |
| Robokassa | On the **Personal account details** tab, copy Result URL (POST method), Success URL, and Fail URL (GET method) to your Robokassa account. Select the MD5 algorithm there | No |
| Beta transfer | Enter **Minimum payment amount** from the provider's terms: a cheaper order, including after points are redeemed, cannot be placed with this method. If the provider asks for notification addresses, find them under **Additional information** | No |
| Sberbank, SBP (Sberbank) | [Internet terminal credentials and notifications](#sberbank) | No |
| Tochka Bank | [Token, account details, and notifications](#tochka) | If you turn on **With fiscalization** |
| Tochka Bank (SBP) | [Token, account details, and notifications](#tochka) | No |

The receipt includes products with the commission and delivery; redeemed points reduce the amount. If the CRM does not send the data, ask the provider how to issue receipts to customers.

## Sberbank and SBP (Sberbank) { #sberbank }

Accepting card and SBP payments requires an internet acquiring contract with Sber.

!!! warning "If another website already accepts payments under this contract"
    Agree on the changes with the person responsible for that website first. A new gateway password replaces the old one, so it must be entered there too. The notification URL changes at once for all internet terminals of the same connection point (merchant).

### Contract with the bank { #sberbank-contract }

1. Prepare the name of your sole proprietorship (IP) or limited liability company (OOO), the taxpayer number (INN), the bank account details, the store website address, the name, phone number, and email of a contact employee, and the details of your online cash register, if you have one.
2. Apply on the [Sber website](https://www.sberbank.ru/ru/s_m_business/bankingservice/sberpay) or through your bank manager: you need internet acquiring for card payments on a Tellem store website. If you need SBP, ask to enable it as well.
3. Before signing, check the fee including taxes, when revenue is credited, and how receipts are sent to customers and what this costs.

If you already have a contract, ask the bank whether the Tellem website can be added to it.

### Internet terminal credentials { #sberbank-terminal }

The steps below use the Russian labels of SberBusiness, Sber's online bank for businesses.

1. After your application is approved, open **Эквайринг → Оборудование** (Acquiring → Equipment) in SberBusiness and select the internet terminal. If it is not listed, ask your manager for the connection status and terminal number.
2. On the **Настройки** (Settings) tab, copy **Логин шлюза** (gateway login). It usually ends with `-api`.
3. For **Пароль шлюза** (gateway password), click **Сгенерировать** (Generate), then **Скопировать пароль** (Copy password). Store the password securely: after you click **Закрыть** (Close), you cannot view it again.

Tellem does not need your SberBusiness sign-in credentials or SMS codes. To test without real payments, ask your manager for a test login and password. For details, see the [Sber help page on the terminal](https://www.sberbank.ru/help/business/sbbol/acquiring/work/100667) (in Russian).

### Payment notifications { #sberbank-notifications }

1. Ask [Tellem support](https://t.me/tellem_tech_bot) for the notification URL.
2. Ask your bank manager for the notification checksum type and the key for verifying notifications. The CRM uses them to make sure that a notification came from the bank.
3. In SberBusiness, open the internet terminal and go to **Настройки → Колбэк-уведомления → Подключить** (Settings → Callback notifications → Connect).
4. Paste the full URL into **Ссылка для уведомлений** (notification URL) and click **Подключить** (Connect). The status should change to **Подключены** (Connected).

For details, see the [Sber help page on callback notifications](https://www.sberbank.ru/help/business/sbbol/acquiring/work/100752) (in Russian).

### Setting up Tellem { #sberbank-setup }

1. Under **New service**, choose **Sberbank** for card payments. For SBP, create a separate **SBP (Sberbank)** service after the bank confirms that it is enabled.
2. Enter the gateway login and password. Turn **Test mode** on for test credentials and off for live ones.
3. Select the **Callback checksum type** given by the bank and fill in **Callback verification key**: a secret key for the symmetric type, or a public key (certificate) for the asymmetric type. Without them, the CRM rejects bank notifications, and the order status updates with a delay.
4. Click **Generate test link for payment** and open the link: a Sber or SBP payment page should appear. If you get an error instead of a link, check the login, password, and **Test mode**.
5. Click **OK** and choose **Save as inactive**.
6. If you entered test credentials, replace them with live ones and turn off **Test mode**. Then [test with a real order](#testing): the payment for the same amount should appear in SberBusiness.

If the order does not get the “Paid” status, disable the method in the chain and contact [Tellem support](https://t.me/tellem_tech_bot). Ask your bank manager about the contract, terminal, and notifications, or see the [SberBusiness help center](https://www.sberbank.ru/help/business/sbbol) (in Russian).

## Tochka Bank and Tochka Bank (SBP) { #tochka }

1. Open the tooltip of the **Access token** field: it shows the path in Tochka's account and the required permissions. Create an access token with these permissions there.
2. Paste the token without `Bearer`. A `client_id` or website builder login will not work.
3. Select the loaded account details: company and merchant for cards, or merchant and account for SBP. If the lists are empty, check the token expiry and permissions, **Sandbox**, and whether the bank has enabled the product.
4. For **Webhook public JWK**, click **Load**. This loads the key that the CRM uses to verify bank notifications.
5. Copy **Webhook URL** to the integration settings in Tochka's account. Select the `acquiringInternetPayment` event for cards or `incomingSbpPayment` for SBP there.

Before turning on **With fiscalization**, activate the service with the bank. The setting applies only to new payment links.

With **Sandbox** on, use Tochka's test credentials. Before live payments, turn it off, replace the token with a live one, and select the account details again. Then [test payment](#testing).

## Method order { #method-order }

Select a row and click **Move up** or **Move down**; on a phone, these commands are under **Actions**. The order is saved immediately and applies to all chains. The first method enabled in the chain is preselected for customers.

!!! note "Online transfer"
    For this previously available method, the app does not show payment details to customers. Disable it under **Catalog → Stores → Payment methods management**. For an existing **New** order, agree on payment with the customer and click [Accept order](orders.md#statuses-and-actions).
