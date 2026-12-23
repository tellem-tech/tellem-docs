---
description: "Change stock at Tellem stores, check availability in a chain, and remove products from sale."
---

<span id="_1"></span>

# Inventory and removing products from sale { #inventory-and-removing-products-from-sale }

Set product quantities in each store or remove a product from sale.

Where: **Catalog → Inventory**.

<span id="_2"></span>
<span id="zero-stock"></span>

<span id="_4"></span>

## Change stock in a store { #by-store }

1. On the **By stores** tab, select a store and, if needed, a product.
2. Change **Quantity** or **On sale** in the row. Changes are saved immediately.
3. To change several rows, select them and click **Actions → Change amount**: you can set a value, add a number, or multiply the quantity. Check the selected rows before applying.

???+ example "Example: cappuccino stock in a store"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Store stock: choosing the store and product, changing a quantity from 0 to 25, turning on sale, then adding 10 to two rows with the quantity action, which leaves 35 and 110.](../../media/crm/crm-inventory-by-store.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-inventory-by-store.en.gif)
    </figure>

If a product is not in the list, click **Add** and select it: a row with quantity 0 appears. You need this:

- in a store created after the products;
- for new products, if **Automatically create assortment** is off in **Settings → General**. After an [import](catalog-import.md), the rows always appear.

You can also change the same stock in the product details, on the **Assortment** tab.

<span id="by-store-chain"></span>

<span id="_3"></span>

## Check chain availability { #check-chain-availability }

The **By retail chains** tab shows how much of a product is available to customers. Change quantities on the **By stores** tab. Both tables can be exported to Excel.

Customers may have less available than the store holds. CRM does not count as available:

- products in “New” and “Pending processing” orders;
- products in carts, if reservation is on;
- products in closed stores and with **On sale** off;
- items on the iiko stop list.

<span id="removing-a-product-from-sale"></span>

<span id="_5"></span>

## Remove a product from sale { #remove-a-product-from-sale }

| Action | Where | What customers see | How to restore |
| --- | --- | --- | --- |
| Turn off **On sale** or set quantity 0 | **By stores**, in every store of the chain | The “Out of stock” label | Turn sales on or set a quantity |
| Archive the product | **Catalog → Products → Actions → Archive** | The product is not in the catalog | **Catalog → Archive → Publish** |
| Turn off **Show in catalog** for a variant | Product details → **Main → Product's variants** | The variant is not in catalog lists but can be selected inside the product card, as in the [color example](product-colors.md) | Turn it on and save the product |

The “Out of stock” label appears when no store of the chain has the product. To remove such products from the catalog, turn off **Assortment with zero quantity** in **Settings → General**.

!!! warning "Products added from the iiko menu"
    Of the actions in the table, only **On sale** suits them. The next [menu update](iiko.md#import-products) reverses quantity 0 and a turned-off **Show in catalog**, and such a product cannot be archived manually. For other ways, see [Remove a dish from sale](iiko.md#stop-selling).

??? example "Example: a product sells out"

    Example with demo data: the product is stocked in one store, so the recording zeroes it only there. The recording shows the Russian interface.

    <figure markdown="span">
    [![The iced cappuccino quantity is set to 0 and the app shows it as out of stock; after “Assortment with zero quantity” is turned off the product is gone from the catalog; after entering 10 it is back with the add button.](../../media/crm/crm-stop-sale-effect.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-stop-sale-effect.en.gif)
    </figure>
