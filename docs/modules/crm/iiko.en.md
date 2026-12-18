---
description: "Connect iiko to Tellem, map terminals and payments, import a menu, and set up table QR codes and stop lists."
---

# iiko { #iiko }

Connect iiko to send orders to the checkout, select tables by QR code, and hide unavailable dishes.

Open **Integrations → iiko**.

## What you need in iiko { #iiko_1 }

- The restaurant's **API key**, an access key from iikoWeb for the required organizations.
- **App ID** and **App Secret**, the connection identifier and secret supplied by the Tellem team; the CRM field for App Secret is **Client secret**.
- A published external menu with prices, an active iikoFront terminal group, and order types for dine-in and pickup.
- A payment type for each online payment method; dining areas and tables if you need table QR codes.

!!! note "Who provides the credentials"
    Obtain the API key from iiko or your service partner. The Tellem team provides App ID and App Secret. Restaurants do not need to register an application on the iiko developer portal. Keep the credentials secret.

Before starting the wizard, [create stores](stores-and-delivery.md), enable **In establishment** and/or **Pickup**, and the required payments. For online payments, [connect a payment provider](payment-providers.md) first.

### Prepare an external menu in iikoWeb { #external-menu }

The steps below use the Russian iikoWeb labels.

1. Open **Внешние заказы → Внешние меню** (external orders and menus). If you already have a suitable menu, open it and skip to step 3.
2. Click **Добавить** (Add) and enter a name, such as “Menu for Tellem”. In **Ресторан для загрузки цен**, choose the restaurant whose prices you want to use. Set **Источник цен** (price source) to **Базовый прайс-лист** (base price list). Choose **Сгенерировать меню** (generate menu), then click **Сохранить** (Save). iikoWeb builds the menu from dishes and products that have a price and a place of sale.
3. Open **Список блюд** (dish list). Check that the menu includes the items, sizes, and extras you need. In iikoOffice, open **Прейскурант → Прейскуранты товаров и услуг** (Price list → Goods and services price lists) and select a date. Compare prices for dishes, sizes, and paid extras with the **Цена** (price) column of the restaurant's base price list. You can also compare the amounts from a regular dine-in sale in iikoFront.
4. Under **Настройки Cloud API → Интеграции** (Cloud API settings → Integrations), open the integration whose API key you use for Tellem. On the **Основное** (General) tab, choose the prepared menu and set **Источник цен → Внешнее меню** (price source → external menu). On the **Подключенные точки** (connected locations) tab, check that the right restaurant is selected. Save your changes.

If the restaurant already uses Tellem, compare the new menu with the current CRM assortment and check which prices will change before switching. Items and sizes missing from the new menu may be removed from the assortment during a [full import](#import-products).

???+ example "Example of creating a menu in iikoWeb"

    The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating an external menu from the base price list and reviewing the dishes in iikoWeb](../../media/crm/iiko-external-menu-setup.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/iiko-external-menu-setup.en.gif)
    </figure>

### What an iiko organization and terminal mean { #terms }

A **Tellem store** is a location where customers place orders; stores and chains appear under **Order destinations** in the wizard.

An **iiko organization** is the venue that owns the menu, payment types, and checkout settings. A **terminal** in the wizard means the iikoFront terminal group receiving orders. Confirm it with the iiko administrator: several physical checkouts can belong to one group.

## Connection { #_1 }

For a new connection, click **Add integration**. To switch menus on an existing connection, click **Configure** on its card. Complete the four steps using **Next**, which validates the current step. **Back** returns to the previous step. Click **Save** on the last step.

### 1. Connection { #credentials }

Enter a connection name, API key, App ID, and Client secret. For several restaurants, first confirm with your iiko partner that the key can access all required organizations.

Click **Next**. If the check fails, [check credentials and access](iiko-errors.md#connection). If a restaurant is missing, ask your iiko partner to check the key's access to its organization.

### 2. Venue connections { #terminals }

Under **Order destinations**, first select the **iiko organization** for each store or chain. The **iiko terminal** field then lists only that organization’s terminals. Select a terminal even if there’s only one.

Changing or clearing the organization clears the terminal in that row only. If a saved terminal is no longer valid, the wizard shows its name or ID below the field. Check the organization and select a terminal again.

When you save, the CRM checks every row with iiko. If it can’t verify a single mapping, none of your changes are saved. Correct the indicated row or [check the connection](iiko-errors.md#connection) and try saving again.

Under **Menus and prices**, select an **External menu** for each organization. If only one menu is available, it is selected automatically. To use the external menu's own prices, leave **Price category** empty. The field shows **Menu prices**. All terminals of one organization within this connection share the same menu and price category. Save the connection and run a [full import](#import-products).

| Operating setup | Mapping |
|---|---|
| One restaurant handles orders together | Store → restaurant organization → its group |
| Independent restaurants | A separate store for each → its organization and group |
| Two storefronts share a checkout | Both → one organization and group; their stop list is shared |
| Separate groups for dine-in and pickup | Separate Tellem stores with matching mappings; agree on the setup with the Tellem team |

!!! note "Mapping limits"
    Complete every row shown in the wizard. Each store has one organization and one group; orders are not distributed by checkout or fulfillment method. A second configuration does not add another terminal to the store.

### 3. Payments { #payments }

For each **online payment by link** method, select an **iiko payment method** for the corresponding store's organization.

Agree on two options with the person responsible for the checkout:

- **Payment processed outside iiko**: an external system has already collected payment.
- **Receipt issued outside iiko**: an external system also issues the fiscal receipt. Leave this off if iiko issues it.

With payment on receipt only, there is nothing to map: continue, and the cashier will collect payment. Any online method added later needs its own mapping.

### 4. Notifications { #notifications }

Add responsible staff, stores, and channels using the [notification recipient guide](crm-notifications.md#seller-recipients). These are the same settings as **Settings → Notifications → iiko errors**.

??? example "Recipient channels and stores"

    The shared recipient settings with demo data. The interface is in Russian.

    <figure markdown="span">
    [![Recipient settings: Telegram and email selected for the demo store.](../../media/iiko-setup/notifications.en.png){ width="1280" height="720" loading=lazy }](../../media/iiko-setup/notifications.en.png)
    </figure>

You can save the connection without recipients, but nobody will receive error messages.

Click **Save**. CRM validates all steps and returns to any incomplete step.

### Check stop lists after saving { #setup-stop-list }

On the connection card, open **Actions → Stop lists**. Check each venue and its successful update time. **Not loaded yet** does not confirm an empty stop list. **Refresh now** queues a request; reopen stop lists to see its result.

**Hourly** mode means instant updates are not connected; see [how stop lists work](#-).

### Check before the first production order { #launch-check }

For each store → organization → terminal mapping, place an agreed test order and check:

- The receiving checkout, items, and total.
- Payment collected by the cashier on receipt, or the correct online payment type.
- Receipt issuance as agreed and the status returning to CRM.
- The current stop list and error recipients for the required store.

New stores or online methods are not connected automatically: open **Configure** and complete new rows. The card shows incomplete setup and stop list update problems. Deleting the configuration stops order transfer for its stores.

<span id="products"></span>

## Products { #_2 }

While iiko is connected, products come from the restaurant menu. You cannot create, copy, or upload from a file an ordinary product: [add products from the menu](#import-products) or [link your existing catalog](#link-existing-products). Buyers cannot check out a product without an iiko link: CRM checks the whole order before creating it and before payment, and the cart is kept if the check fails. A store without a [link to an iiko venue](#terminals) shows no products.

Change linked product data in iiko: the menu import updates the name, description, price, article code, category, weight, nutrition facts, sizes, and extras. In the CRM product card you can change only:

- the variant photo, if iiko had no photo for this dish or size during the import. Once iiko has a photo, the import replaces the main photo and photo editing becomes unavailable;
- the [store quantity](inventory.md#by-store). It applies until the next full menu import.

**Catalog → Products → Create → Add from iiko** opens the list of connections: choose a restaurant and import its menu or link products. Orders use Tellem prices.

<span id="import-menu"></span>

### Add or update a restaurant menu { #import-products }

After you save the connection, CRM updates the configured restaurants' menus once an hour and when iiko sends a menu change event. No open window is required. If events are not connected or are missed, hourly updates continue. To start an update manually, follow the steps below. View the results under **Integrations → iiko → Operation history**.

Open an import's **Details** in history to see created and changed menu items, automatic archiving and restoration, reasons, and links to products. Totals cover the entire menu. If there are too many diagnostic rows, the report shows how many were omitted; all created and changed menu items are retained.

!!! warning "Import enables product visibility"
    Publish the menu in iiko when it is ready for sale. A full import, including an automatic update, can immediately show new items in the storefront if they are visible in iiko and in stock. The import enables **Show in catalog** for items visible in iiko, including product cards previously hidden in CRM. To change a linked product's name, description, or price, make the change in iiko and repeat the import.

1. In **Integrations → iiko**, find the restaurant on the connection card and click **Import products** in its row.
2. Under **Entire menu**, click **Add products from iiko**. The import starts when the results window opens.
3. Review created and updated products, skipped items, errors, and warnings in the report. Find a product by name or article code and select its row to preview the photo, price, stock, extras, and sizes. Where available, compare the price of a regular item, the prices for each size of a dish, and the price of a paid extra with the external menu. Use the button that opens the product card to check it in the catalog.

If the import stops, read the message in the results window. If iiko returned no menus, check that the menu is published in iiko and that the connection can access it. If CRM asks you to select an external menu, select it under **Menus and prices** in the connection settings. If iiko denied access, check the connection's permissions for the selected restaurant and menu. Then run the import again.

???+ example "Example: selecting and importing the entire menu"

    The recording shows the Russian interface.

    <figure markdown="span">
    [![Selecting the external menu, starting a full import, and viewing the results in CRM](../../media/crm/iiko-menu-import.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/iiko-menu-import.en.gif)
    </figure>

CRM adds missing products and categories, including dishes with sizes and supported extras. Categories with the same name are reused. Repeating the import updates names, descriptions, categories, prices, photos, sizes, extras, and availability without duplicates. Prices retain the fractional precision of the store currency. If iiko has no photos or the complete set cannot be downloaded, the existing CRM card keeps its photos.

During a full import, CRM uses the external iiko menu's group order when one is set. Categories stay in their existing branches. To change the order, rearrange the groups in iiko, publish the menu, and repeat the import. Changing the order of a shared category affects every menu that uses it.

During a full import, CRM adds group photos from the iiko menu to categories without images and keeps existing category photos. If a photo is missing, check the group's name and image in the published iiko menu, then repeat the import.

If a dish or size is missing from the catalog, open the import's **Details**. If one size has an error, CRM continues updating the other sizes. If the report shows an error, correct the data in iiko and repeat the import.

If an extra has no price, CRM removes it from the available choices. For example, coffee and the other syrups stay on sale if the remaining choices meet the selection rules. If the rules can't be met, CRM skips the dish or size. For an existing item, CRM takes it off sale and keeps its product card and stock. You can find the dish, size, and extra in the report. After correcting the price in iiko, repeat the import or wait for the hourly update.

Confirmed removal of a dish or size from the selected menu removes it from the restaurant's assortment. When no store retains it in its assortment, CRM archives the product. If the restaurant shares a warehouse with another store, CRM preserves the shared assortment and notes this in the report. Returning a dish or size with its original iiko link restores the same card and preserves order history. You cannot copy, delete, manually archive, or restore linked products or their groups in CRM. Change the menu in iiko and update it in CRM. Stop lists and zero stock do not archive products by themselves.

Restaurants of one connection with the same **External menu** and **Price category** settings share dish cards, while each store keeps its own availability and stop list. If a dish's data differs between their menus, the report shows a mismatch for that dish: CRM keeps its card unchanged until the data matches and updates the rest of the menu. Both stores keep the dish's previous price, while each store takes availability from its own restaurant's menu: a hidden or removed size goes off sale in that store only. A dish the store does not have yet appears there once the data matches. If a card is already used by another iiko connection or by a restaurant with another menu or price category, the report shows a conflict: CRM does not overwrite shared data. If one of the restaurants sharing cards gets another external menu or price category, imports of both stop with a conflict until the settings match again. If the previous assortment's source is unconfirmed, CRM does not remove that assortment. Check restaurant bindings before repeating the import.

The import updates inventory at the warehouse of the store linked to the iiko terminal. If one terminal serves several points of sale, set them to use the same warehouse. Use a separate warehouse for each terminal binding. Check the result under **Catalog → Inventory → By stores**.

CRM rounds positive iiko limits down to whole units, sets zero for stopped items, and shows a nominal quantity for items without a limit. That quantity may differ from the actual number of portions. CRM tracks quantities per size. A full import replaces quantities for imported items, including values entered manually. CRM keeps the quantities for previously linked products whose stock you manage manually in CRM.

CRM enables **On sale** for new items that are visible in iiko. If you hide a group, dish, or size in iiko, the import turns off **On sale** for those items under **Inventory**. When you show an item in iiko again, the import turns the setting back on only where it previously turned it off.

If you see a stock warning, CRM keeps the product cards and previous quantities for the affected terminals. Open **Details** in the operation history and check the store's warehouse mapping and the iiko stop list. After fixing the issue, repeat the import or wait for the hourly update. If the warning concerns a transfer from an old warehouse, contact support.

!!! warning "An empty menu removes products from sale"
    If loading fails, CRM keeps the existing assortment. If the menu is incomplete, CRM waits for a complete import before removing missing items. If iiko confirms that the selected menu is empty, CRM removes the previous items. Check a menu's contents before switching to it.

Closing the window stops the import started from that window while preserving completed work. An independent automatic update continues running. Running the import again adds the remainder without duplicates. The summary shows processed sizes and extras; after a stop or errors, review the unprocessed part.

### Link existing products { #link-existing-products }

In the restaurant row, click **Import products → By article code**. Linking starts when the results window opens.

Each product or variant's article code must exactly match its iiko code, including leading zeros, case, and spaces. The whole catalog is checked, including hidden and archived items. Dishes with sizes cannot be linked this way: use [menu import](#import-products).

Linking preserves product cards, prices, photos, stock, and history; no new products are created. Review linked and skipped items in the report. Correct empty or ambiguous codes and other reported causes, then repeat: existing links remain. If menu retrieval fails, the catalog is unchanged. To load extras for linked products, run a [full import](#import-products), allowing for its effect on prices and product visibility.

### Sizes and extras { #sizes-and-extras }

A full import creates dish sizes as product variants with their own prices and stock. Change the size selection in iiko: after the next full import, removed sizes become unavailable, while returning sizes keep their existing cards. You cannot create or delete these variants manually in CRM.

Open the linked product’s **Modifiers** tab and click the name of an extra. The window shows its **Sale status**, prices by size, and photo if the menu includes one. Expand **Selection rules** to check how many units a customer can add. CRM updates the status when it imports the iiko menu. If a price is missing, **Reason for unavailability** tells you where to set it. To change the extra, edit it in iiko and [update the menu](#import-products).

??? example "View an extra imported from iiko"

    <figure markdown="span">
    [![An administrator opens an imported iiko extra and checks its price and selection rules.](../../media/crm/iiko-modifier-detail.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/iiko-modifier-detail.en.gif)
    </figure>

Customers cannot order a linked dish before the first full import. Extras do not create separate catalog products.

Customers choose sizes and extras in the [product card and cart](../app/ui-and-pages.md#product-card). CRM orders show the selected size, extras, and their quantities. Promotions and birthday discounts reduce the dish or selected size price; extras are added without that discount.

## Orders { #_3 }

Mapped stores send orders without a separate custom integration. **In establishment** and **Pickup** are supported. In iikoFront, the number is **T** followed by the CRM number, with **Tellem** as the source; customer contacts and comments are included.

| Payment | When the order is sent | Further processing |
|---|---|---|
| On receipt | Immediately as **New**, without payment | The cashier collects payment and closes the order |
| Online by link | After **Paid** | Closes automatically; [payment mapping](#payments) is required |

An order closed in iiko becomes **Completed** in CRM; a canceled or deleted one becomes **Canceled**. CRM also checks statuses if an event is delayed; closing again does not award bonuses twice.

If iiko accepted an order but reported an error, its status becomes **Pending processing**, or **Getting ready** with one open warehouse. The reason appears in history and a notification. [Check the order at the checkout](iiko-errors.md#first-check) before resending; a transfer error does not mean the customer needs to pay again.

## Tables and QR codes { #qr- }

[Create and print a QR code for an iiko table](stores-and-delivery.md#table-qr).

## Stop lists { #- }

A stop list contains dishes whose sale is restricted by the checkout. At zero or lower quantity, CRM hides the dish in every store using that terminal, even if showing products with zero stock is enabled. A positive quantity limits purchases at checkout. A size-specific stop applies to that size; a general dish stop applies to all its sizes. Hiding individual extras through the stop list is not supported.

After a stop is removed, CRM availability settings apply again: manual disabling, warehouse stock, and reservations. A stop list update alone does not overwrite warehouse stock; products added from the menu receive stock updates during [import](#import-products).

Updates arrive through iiko events and hourly checks. If iiko already has another event recipient, Tellem preserves it and uses hourly checks. On failure, the last successful list stays in effect. For a manual check, open the [connection's stop lists](#setup-stop-list).

CRM checks the cart before creating an order and payment link. If a dish is unavailable, the customer must remove it or reduce its quantity; if the check fails, they must try checkout later.

## If something does not work { #_4 }

Open the [instructions for the error cause](iiko-errors.md). Under **Integrations → iiko → Operation history**, find the record by order and time. A successful operation does not confirm that the order reached the checkout: [check with the cashier](iiko-errors.md#first-check) before resending.
