import { patch } from "@web/core/utils/patch";
import { ProductCard } from "@point_of_sale/app/components/product_card/product_card";

patch(ProductCard.prototype, {
    setup() {
        super.setup(...arguments);
        var total=0
        for(let i=0;i<this.props.product.product_variant_ids.length;i++)
        {
            total+=this.props.product.product_variant_ids[i].qty_available
        }
        this.available_qty = total || 0;
        super.setup(...arguments);
    },
});
