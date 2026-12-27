---
description: "Connect iiko to Tellem, map terminals and payments, import the menu, and set up table QR codes and stop lists."
---

# iiko { #iiko }

Connect iiko to sell dishes from the restaurant menu, send orders to the till, select tables by QR code, and hide dishes on the stop list. Only **In establishment** and **Pick up** orders are sent to the till.

Open **Integrations → iiko**.

!!! warning "Once iiko is connected, only dishes from its menu are sold"
    Customers cannot order your previous CRM products until you link them to iiko and import the menu. Prepare the menu in advance and complete the [remaining steps](#after-saving) right after connecting.

## What to prepare { #iiko_1 }

- The restaurant's **API key** from iikoWeb. iiko or your service partner provides it. The key must have access to every iiko organization that will receive orders.
- **App ID** and **App Secret**. The Tellem team provides them; you do not need to register an application on the iiko developer portal. In CRM, the field for App Secret is **Client secret**.
- In iiko: a published external menu with prices, an active iikoFront terminal group, order types for dine-in and pickup, and a payment type for each online payment method. Table QR codes also need dining areas and tables.
- In CRM: [stores](stores-and-delivery.md) with **In establishment** and/or **Pick up** and the required payment methods. For online payments, [connect a payment provider](payment-providers.md) first.
- If CRM already has products that iiko also sells, make their article codes the same as the dish codes in iiko beforehand. After connecting, you will [link the products](#link-existing-products) by these codes.

Keep the credentials secret.

### Prepare an external menu in iikoWeb { #external-menu }

The steps below use the Russian labels of iikoWeb and iikoOffice.

1. In iikoWeb, open **Внешние заказы → Внешние меню** (external orders and menus). If you already have a suitable menu, open it and go to step 4.
2. Click **Добавить** (Add) and enter a name, such as “Menu for Tellem”. In **Ресторан для загрузки цен**, choose the restaurant whose prices you want to use. Set **Источник цен** (price source) to **Базовый прайс-лист** (base price list).
3. Choose **Сгенерировать меню** (generate menu) and click **Сохранить** (Save). iikoWeb builds the menu from dishes and products that have a price and a place of sale.
4. Open **Список блюд** (dish list) and check that the menu includes the items, sizes, and extras you need.
5. Check prices in iikoOffice: open **Прейскурант → Прейскуранты товаров и услуг** (Price list → Goods and services price lists), select a date, and compare dishes, sizes, and paid extras with the **Цена** (price) column of the restaurant's base price list.
6. Return to iikoWeb, open **Настройки Cloud API → Интеграции** (Cloud API settings → Integrations), and select the integration whose API key you use for Tellem.
7. On the **Основное** (General) tab, choose the menu and set **Источник цен → Внешнее меню** (price source → external menu). On the **Подключенные точки** (connected locations) tab, check the restaurant and save your changes.

If the restaurant already uses Tellem, compare the new menu with the CRM catalog before switching: the [import](#import-products) replaces prices and removes items missing from the new menu.

??? example "Example of creating a menu in iikoWeb"

    The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating an external menu from the base price list and opening the list of dishes in iikoWeb](../../media/crm/iiko-external-menu-setup.gif){ width="960" height="540" loading=lazy }](../../media/crm/iiko-external-menu-setup.gif)
    </figure>

## Connection { #_1 }

Click **Add integration** and complete four steps. To change the menu, terminal, or payments of an existing connection, click **Configure** on its card. Changes are saved only by **Save** on the last step.

Map all CRM stores in one connection: the wizard requires a completed row for each of them, and a second connection for the same stores cannot be saved.

### 1. Connection { #credentials }

Enter a connection name, API key, App ID, and Client secret, then click **Next**. If the check fails, [check credentials and access](iiko-errors.md#connection).

<span id="terms"></span>

### 2. Venue connections { #terminals }

An **iiko organization** is your restaurant in iiko. An **iiko terminal** is the iikoFront terminal group that receives orders; it can include several physical tills. Ask the iiko administrator which group to use.

1. Under **Order destinations**, select the **iiko organization** for each store or chain, then the **iiko terminal**. Select a terminal even if there is only one. If an organization is missing, ask your iiko partner to check the key's access to it.
2. Under **Menus and prices**, select an **External menu** for each organization. To use that menu's own prices, leave **Price category** empty.

| Operating setup | Mapping |
|---|---|
| One restaurant | Store → restaurant organization → its terminal |
| Independent restaurants | A separate store for each → its organization and terminal |
| Several stores with a shared till, separate or in one chain | All → one organization and terminal. They share a stop list, but [stock from iiko is not updated](#stock). Agree on the setup with the Tellem team |
| Different tills for dine-in and pickup | Separate Tellem stores, each with its own terminal. Agree on the setup with the Tellem team |

Each store has one iiko terminal: CRM cannot distribute its orders by till or fulfillment method.

When you save, CRM checks every row with iiko. If even one cannot be confirmed, none of your changes are saved. Correct the indicated row or [check the connection](iiko-errors.md#connection) and save again.

### 3. Payments { #payments }

For each online payment method that uses a link, select an **iiko payment method**. Agree on two options with the person responsible for the till:

- **Payment processed outside iiko**: another system has already collected the payment.
- **Receipt issued outside iiko**: another system also issues the fiscal receipt. Leave this off if iiko issues it.

If customers pay only on receipt, there is nothing to map: continue to the next step.

### 4. Notifications { #notifications }

Add the staff who should learn about failures and [choose their stores and channels](crm-notifications.md#seller-recipients). Without recipients, nobody receives error messages. The same list is available under **Settings → Notifications → iiko errors**.

Click **Save**.

??? example "Example: the four connection steps"

    The recording shows the Russian interface.

    <figure markdown="span">
    [![Setting up an iiko connection: access keys, terminal and menu, payment mapping, a message recipient, and the card with the status Настроена (configured)](../../media/crm/crm-iiko-connect.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-iiko-connect.gif)
    </figure>

## After saving { #after-saving }

1. If CRM already has products, [link them by article code](#link-existing-products) right away. CRM imports the menu by itself every hour. If a product's article code does not match the iiko code by then, a new card appears for the dish, and the old one can no longer be linked to it.
2. [Import the menu](#import-products).
3. [Check the stop lists](#setup-stop-list).
4. [Place a test order](#launch-check).

!!! warning "If you add a store or online payment method later"
    Open **Configure** and complete the new rows: the connection card does not warn you about them. Until then, the new store shows no products, and orders paid by the new method are not sent to the till.

### Check the stop lists { #setup-stop-list }

On the connection card, open **Actions → Stop lists**. Each venue must have a last update time. **Not loaded yet** does not mean that the stop list is empty: click **Refresh now** and open the stop lists again to see the result. For details, see [how stop lists work](#-).

??? example "Example: checking the stop list"

    The image shows the Russian interface.

    <figure markdown="span">
    [![The stop list window: the demo store has 2 items in the stop list, the time of the last update, cocoa and a waffle with zero stock, and the Refresh now button.](../../media/crm/crm-iiko-stop-list.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-iiko-stop-list.png)
    </figure>

### Place a test order { #launch-check }

Place an order in each store and check that:

- the order reached the right till with the correct items and total;
- the cashier collected payment on receipt, or the order has the correct online payment type;
- the receipt was issued as agreed;
- the order status returned to CRM.

<span id="products"></span>

## Menu and products { #_2 }

Manage dishes in iiko: the menu import transfers them to CRM. While iiko is connected, you cannot create or copy an ordinary product or upload one from a file.

<span id="import-menu"></span>

### Update the menu { #import-products }

CRM updates the menu once an hour and when iiko reports a menu change. To avoid waiting, start an import yourself:

1. In **Integrations → iiko**, click **Import products** in the restaurant's row.
2. Under **Entire menu**, click **Add products from iiko**. Keep the window open until the report appears: closing it stops the import.
3. Review errors and warnings in the report. Compare the prices of dishes, sizes, and paid extras with the iiko menu.

Reports of all imports, including automatic ones, are kept in **Operation history**: select a record and click **Details**.

!!! warning "Publish a menu in iiko only when it is ready for sale"
    New dishes visible in iiko may appear to customers immediately. If iiko confirms that the menu is empty, CRM removes the previous dishes. If loading fails, the assortment is kept; if the menu is incomplete, CRM does not remove missing dishes.

What the import does with CRM data:

| Data | Result |
|---|---|
| Name, description, category, price, article code, weight, nutrition facts, sizes, extras | Replaced with iiko data. You cannot change them in CRM |
| Main photo | Replaced with the iiko photo. You can upload your own only if iiko has none |
| **Show in catalog** | Turned on for all dishes visible in iiko, even if the card was hidden |
| **On sale** | Turned off for dishes hidden in iiko and turned on when they are shown again. If you turned it off yourself, the import does not turn it on |
| Quantity | Replaced for products added from the menu. Kept for linked products whose quantity you manage manually |

CRM takes the category order from the iiko menu groups. A group photo is added only to a category without its own image.

??? example "Example: selecting and importing the entire menu"

    The recording shows the Russian interface.

    <figure markdown="span">
    [![Selecting the external menu, starting the import, a report with 18 created and 3 skipped items, a product preview, and the new products in the catalog](../../media/crm/iiko-menu-import.gif){ width="960" height="540" loading=lazy }](../../media/crm/iiko-menu-import.gif)
    </figure>

### Remove a dish from sale { #stop-selling }

**Temporarily.** Add the dish to the iiko stop list or turn off **On sale** under [**Catalog → Inventory → By stores**](inventory.md#remove-a-product-from-sale). Do not set the quantity to 0 for a product added from the menu: the next import replaces it.

**Permanently.** Remove the dish from the iiko menu: the import takes it off sale in this restaurant. If no restaurant has the dish, its card is archived. Return the dish to the menu, and the card is restored. You cannot copy, delete, archive, or restore iiko products manually.

### A dish did not appear or disappear { #missing-dishes }

If an import does not start or stops, follow the message in its window. Otherwise, open **Details** in the operation history:

| What you see | Cause | What to do |
|---|---|---|
| The dish is missing; the report says “Article code is already used in CRM” | The catalog has a product with this article code that is not linked to iiko | [Link the product by article code](#link-existing-products). A dish with sizes cannot be linked: change the article code of the old product |
| An extra cannot be selected; a dish or size is not sold | The extra has no price. If the selection rules cannot be met without it, the whole dish or size goes off sale | Set the extra's price in iiko |
| A dish was removed from the iiko menu but is still sold | While the report has an error, conflict, or stock warning, CRM does not remove missing dishes. A dish also stays if the warehouse is shared with another restaurant | Resolve the cause shown in the report |
| Stock warning | CRM did not receive the stop list or could not determine the warehouse. The previous quantity is kept | Check the [stop lists](#setup-stop-list) and [warehouses](#stock). If the warning concerns a stock transfer from an old warehouse, contact [support](https://t.me/tellem_tech_bot) |
| The photo did not change | The iiko menu has no photo, or it could not be loaded | Check the photo in iiko |

After correcting the cause, repeat the import or wait for the hourly one.

### Stock { #stock }

CRM records stock from iiko in the warehouse that is created together with a store. Each iiko terminal must have exactly one such warehouse. The import does not update stock if:

- the terminal is mapped to different stores or to a chain with several stores;
- the same store is mapped to two terminals: on its own and as part of a chain.

During the import, CRM takes quantities from the iiko stop list, separately for each size:

- a dish with a limit gets the whole part of the limit;
- a stopped dish gets 0;
- a dish without a limit gets 999. This is a nominal stock level, not the number of portions.

For a dish with sizes, set a limit in iiko for each size. If the limit is set only for the whole dish, sizes without their own limit get 0 and are not sold.

### Link products that are already in CRM { #link-existing-products }

!!! warning "The import replaces prices, descriptions, and photos"
    Linking itself does not change product cards. But the next import, manual or hourly, [replaces their data](#import-products) with iiko data. Before linking, check prices, descriptions, and photos in the iiko menu. You cannot change or undo a link in CRM.

1. Check article codes. The code of a product or of each variant must exactly match the dish code in iiko, including leading zeros, case, and spaces.
2. In **Integrations → iiko**, click **Import products** in the restaurant's row, then **Link existing products** under **By article code**. You can also open the connections from the catalog: **Catalog → Products → Create → Add from iiko**.
3. Review skipped products in the report, correct the causes, and repeat. Existing links are kept.
4. [Import the menu](#import-products). Until then, customers cannot order the linked dishes.

CRM checks the whole catalog, including hidden and archived products. Dishes with sizes cannot be linked this way: the menu import adds them.

??? example "Example: linking products by article code"

    The recording shows the Russian interface.

    <figure markdown="span">
    [![Linking products to iiko: opening iiko from the product list, importing products, linking existing products, and a report with three linked products](../../media/crm/crm-iiko-product-link.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-iiko-product-link.gif)
    </figure>

??? example "What the linking report looks like"

    The screenshot shows the Russian interface.

    <figure markdown="span">
    [![The linking report: two products linked to iiko, two linked earlier, and Капучино (cappuccino) skipped with a reason](../../media/crm/crm-iiko-link-result.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-iiko-link-result.png)
    </figure>

### Sizes and extras { #sizes-and-extras }

Dish sizes become product variants with their own price and stock. You cannot create or delete such a variant in CRM: change the sizes in iiko and [update the menu](#import-products). Extras do not become separate products.

To check an extra, open the **Modifiers** tab of the product card and click the extra's name. If the extra cannot be selected, see **Reason for unavailability**. Extras are also changed in iiko.

??? example "Example: an extra with a price for each size"

    The screenshot shows the Russian interface.

    <figure markdown="span">
    [![The oat milk extra: 40 RUB for the 250, 400, and 600 ml sizes, in the milk choice group](../../media/crm/crm-iiko-modifiers.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-iiko-modifiers.png)
    </figure>

Customers choose sizes and extras in the [product card and cart](../app/ui-and-pages.md#product-card). Promotions and birthday discounts reduce the price of the dish or size, but not of extras.

??? note "Several restaurants with one menu"

    Restaurants with the same **External menu** and **Price category** share dish cards. Each keeps its own availability and stop list.

    - **The dish's data differs in iiko.** The card and price do not change until the data matches, and the dish does not appear in a restaurant that did not have it yet. The rest of the menu is updated. Make the dish's data identical in iiko.
    - **Restaurants have different menus or price categories but share a dish.** The import stops with a conflict. If you changed the menu of one restaurant that shares cards, both imports stop. Select the same menu and price category for both.

## Orders { #_3 }

At the till, the order number is **T** followed by the CRM number, and the source is **Tellem**. Items at Tellem prices, customer contacts, and the comment are sent.

| Payment | When the order is sent to the till | Who closes the bill in iiko |
|---|---|---|
| On receipt | Immediately, as **New** | The cashier, after collecting payment |
| Online by link | After **Paid** | CRM, as soon as iiko accepts the order. [Payment mapping](#payments) is required |

- An order closed in iiko becomes **Completed** in CRM; a canceled or deleted one becomes **Canceled**.
- For an order paid online, **Completed** means that the bill is closed, not that the order was handed over. Check readiness and handover at the till.
- Canceling an order in CRM does not cancel it at the till: cancel it in iiko as well.

!!! warning "The order list does not show a failed transfer"
    The status stays the same or changes to **Pending processing**, or to **Getting ready** if there is only one store. An **iiko errors** notification and the operation history report the failure. CRM does not send the order again: [check the till and follow the instructions](iiko-errors.md#first-check). The customer does not need to pay again.

## Tables and QR codes { #qr- }

[Create and print a QR code for an iiko table](stores-and-delivery.md#table-qr).

??? example "Example: printing a table QR code"

    The recording shows the Russian interface.

    <figure markdown="span">
    [![Printing a table QR code: selecting the store, refreshing the tables, table 5 in the bar, the preview with its caption, and copying the link.](../../media/crm/crm-iiko-table-qr.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-iiko-table-qr.gif)
    </figure>

## Stop lists { #- }

CRM hides a dish with a quantity of zero or less in every store that uses this terminal, even if showing products with zero stock is enabled. A positive quantity limits purchases at checkout. A size stop applies only to that size; a dish stop applies to all sizes. Extras are not hidden by the stop list.

Changes arrive from iiko immediately. If the connection card says “Stop lists update once an hour”, instant updates are not connected, for example because iiko already has another event recipient: Tellem does not replace it. If an update fails, the last received list stays in effect. You can refresh it manually in the [connection's stop lists](#setup-stop-list).

If a stop was removed but the dish did not return, check that **On sale** is turned on. Then wait for the hourly import or [update the menu](#import-products): the quantity is updated with it.

At checkout, CRM checks availability in iiko once more. If there is not enough of a dish, the customer must remove it or reduce the quantity. If iiko does not respond, the order cannot be placed.

## If something does not work { #_4 }

Open the [instructions for the error cause](iiko-errors.md). A **Success** result in the operation history does not confirm that the order reached the till: [check with the cashier](iiko-errors.md#first-check).
