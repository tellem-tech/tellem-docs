---
description: "Group Tellem products by color: configure a template, variants, stock, and customer color selection."
---

<span id="_1"></span>

# Combining two products by color { #combining-two-products-by-color }

Combine separate products into one so customers can choose a color directly in the product card.

Where: **Catalog → Products**.

If the products do not exist yet, there is nothing to merge: click **Create → Create variants**, enter the group name and category, [add the attribute](#3-add-the-color-attribute), create a variant for each color, and continue with [step 4](#4-assign-colors-to-variants).

!!! warning "Before merging"
    Record the article codes, stock by store, weight, and dimensions: you will need to enter them again after merging. Saving the new group replaces the original products, and the old values will no longer be available.

<span id="1"></span>

## 1. Prepare two products { #1-prepare-two-products }

Choose regular products with no orders, [modifiers](product-modifiers.md), or modifier groups. You cannot merge products while iiko is connected: dish variants are created from [menu sizes](iiko.md#sizes-and-extras).

<span id="2"></span>

## 2. Merge the products { #2-merge-the-products }

1. Find the products and select them using the checkboxes.
2. Open **Actions → Transform to variants**. If this option is missing, turn on **Group variative products** above the list.
3. In the product editor, fill in **Name of group** and check the category.

<span id="3"></span>

## 3. Add the Color attribute { #3-add-the-color-attribute }

1. On **Main**, under **Variative attributes**, click **Create**.
2. Select the **Color** template (“Цвет”) and click **Select**. If it does not exist, create a template in the same window with the name and type **Color**.

Customers see colored circles only for an attribute of the **Color** type. A text attribute with the same name shows text buttons.

???+ example "Example: from two products to the Color attribute"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Merging products by color: Group variative products is selected, “Demo matcha” is typed into the search, two rows are ticked, Actions → Transform to variants opens the product editor, “Demo matcha” is entered as the group name, then Create under Variative attributes opens the templates, Color is ticked and Select is clicked; the Color attribute appears in the block.](../../media/crm/crm-product-colors-merge.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-product-colors-merge.gif)
    </figure>

<span id="4"></span>

## 4. Assign colors to variants { #4-assign-colors-to-variants }

1. In the variants list, select a variant and click **Edit**.
2. Under **Variative attributes**, click **Edit** in the **Color** row. Choose an existing color or **Create…** to set a name and shade.
3. Check the photo and price, then enter the article code, weight, and dimensions. Click **Save**.
4. Repeat for the other variant. The colors of the variants must differ.

The **Show in catalog** switch in the variants list determines how many cards appear in the category:

- **One card:** leave the switch on for one variant. The other colors are available through the selector inside the card.
- **A card for each color:** turn the switch on for all variants.

If the only shown variant sells out while [products with zero quantity](inventory.md#remove-a-product-from-sale) are hidden, the card disappears from the category together with the other colors. Turn on the switch for another variant.

<span id="5"></span>

## 5. Set stock and save { #5-set-stock-and-save }

1. On **Assortment**, select a store and click **Edit** in the variant's row. Enter the quantity and confirm with the checkmark button.
2. Repeat for the other variants and stores.
3. Click **Save** at the bottom of the product editor. If CRM offers to configure empty stock, choose **Yes**, or **No** if the product is not yet sold in those stores.

???+ example "Example: colors, article codes, and stock of the variants"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Colors and stock of the variants: the pink variant is ticked and Edit opens its card, the color Pink is created under Variative attributes, the article code DEMO-PINK is entered and Save is clicked. For the green variant, the article code DEMO-GREEN is entered and the ready color Green is picked. Show in catalog is turned off for green, both variants get a quantity of 30 on Assortment, and Save with the answer No finishes.](../../media/crm/crm-product-colors-variants.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-product-colors-variants.gif)
    </figure>

<span id="6"></span>

## 6. Check the customer experience { #6-check-the-customer-experience }

Open the product in the app: the color name and colored circles appear below the price. Tap each circle and check the photo, price, and stock. The purchase buttons apply to the selected color. More details: [Storefront and cart](../app/ui-and-pages.md).

???+ example "Example: choosing a color in the product card"

    Example with demo products. The recording shows the Russian interface.

    <figure markdown="span">
    [![App: a customer opens the catalog and the Matcha category, then the Demo matcha pink card with the label Color: Pink and two colored circles. Tapping the green circle opens Demo matcha green with the article code DEMO-GREEN, and tapping the pink circle brings back the first variant.](../../media/app/app-product-colors.gif){ width="960" height="540" loading=lazy }](../../media/app/app-product-colors.gif)
    </figure>
