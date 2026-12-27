---
description: "Create categories, products, and variants, add images, use the archive, and control catalog visibility in Tellem."
---

<span id="_1"></span>

# Categories and products { #categories-and-products }

Create categories and products, then set [stock](inventory.md#by-store). To upload a file, use [catalog import](catalog-import.md).

Where: **Catalog → Categories**, **Catalog → Products**, **Catalog → Archive**.

<span id="_2"></span>

## Create categories { #categories }

1. In **Catalog → Categories**, click “Create” and enter a name. Add a square image up to 10 MB if needed.
2. For a nested category, select “Parent category”. If a category is selected in the list before creation, the field is already filled in: clear it to create a top-level category.
3. Save.

Change the order and nesting by dragging:

- Change the order: drag a category to the top or bottom edge of another row. It moves to where the line appears.
- Nest a category: drop it on the middle of another row.
- Move it back to the top level: drag it to the uncategorized row.

A crossed-out eye marks a category that customers do not see in the catalog. Hover over the icon to see why.

??? example "Example: creating and nesting a category"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating a category: Create, the image, the name, the empty parent category field and Save; the new row is dragged above the desserts category and then onto it; the subcategory in the list and in the app.](../../media/crm/crm-category-create.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-category-create.gif)
    </figure>

While a category and its subcategories have no products visible to customers in the selected chain, it stays hidden in both the catalog and home page collections. [How to check stock in a chain](inventory.md#check-chain-availability).

“Remove from category” makes a product uncategorized. The catalog does not show uncategorized products, but the app search finds them. To stop sales, [change the availability](inventory.md#remove-a-product-from-sale) or [archive the product](#archive).

!!! warning "Deleting a category removes its products from sale"
    Deleting a category also deletes its subcategories. Their products are archived and become uncategorized. To restore them for customers, publish the products from the archive and assign a new category.

<span id="_3"></span>

## Create a product { #products }

In **Catalog → Products → Create**, choose the appropriate method:

| Method | When to use it |
| --- | --- |
| “Create single” | A separate product without a color, size, or other variant selector |
| “Create variants” | One product with a choice of color, size, or volume. Each variant has its own price, article code, and photo |
| “Add from iiko” | Products from the restaurant menu. While the [integration](iiko.md#products) is connected, this is the only method |

A single product:

1. On the “Main” tab, enter the name, category, and sale price.
2. Under “Images”, add up to 6 photos of up to 10 MB each; a 1:1 ratio is recommended. Customers do not see pictures inserted in “Description”.
3. On the “Assortment” tab, set the quantity by store.
4. Save. If some stores still have zero quantity, CRM offers to set it. Answering “No” saves the product without stock in those stores.

???+ example "Example: creating a simple product"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating a simple product: Create, then Create single, the name, price, category, article code and photo, the quantity in a demo store, then Save; the new product is the first row of the list.](../../media/crm/crm-product-create.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-product-create.gif)
    </figure>

To let customers order gift wrap or another extra with a product, [add a modifier](product-modifiers.md).

### A product with variants { #product-variants }

A “variative attribute” is the property customers use to choose a variant: color, size, or volume. Add at least one and set the price, article code, and photo of each variant. You cannot create two variants with the same set of values, such as “red, M”.

[How to set up a color selector and merge existing products](product-colors.md).

### Weight for delivery { #delivery-weight }

If a carrier delivers your orders, fill in “Weight, g”: the [delivery calculation](delivery.md) depends on it. For a product without a weight, CRM uses the default weight from the delivery settings. The product's length, width, and height are not used in the calculation.

The field is in the variant record. For a single product, turn on “Display products list” above the list, select the product, and click “Edit”.

<span id="list-actions"></span>

<span id="_4"></span>

## Find and change products { #change-or-remove-products }

In **Catalog → Products**, search by all or part of a name, category, or article code (SKU). To see article codes on a wide screen, click the gear above the table and turn on “Article”. The arrow in a product row opens its variants.

To change several products at once, select their rows and open “Actions”. Check the whole selection before changing price, quantity, or category.

Duplicating a product does not copy its article code, weight, dimensions, stock, or modifiers: fill them in for the new product. Photos are copied only with “Product's photos” checked.

## Remove and restore a product { #archive }

- **Stop sales temporarily:** [change the availability](inventory.md#remove-a-product-from-sale).
- **Hide regardless of stock:** select the product and choose “Actions → Archive”. To restore it, click “Publish” in **Catalog → Archive**.
- **Delete:** a product used in an order cannot be deleted from the regular list, so archive it first. It can be deleted from the archive if it is not in an unfinished order.

!!! info "If iiko is connected"
    Manage dishes in the iiko menu: [how to remove a dish from sale](iiko.md#stop-selling), [sizes and extras](iiko.md#sizes-and-extras). You cannot create, copy, or merge products in CRM, and you also cannot delete, archive, or restore iiko products. Clear the selection of iiko products before an action on regular products. You cannot delete a category with active iiko products.
