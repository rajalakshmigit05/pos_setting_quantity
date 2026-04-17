import { ActionpadWidget } from "@point_of_sale/app/screens/product_screen/action_pad/action_pad";
import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";

patch(ActionpadWidget.prototype, {
    get is_available(){
        super.setup(...arguments);
        var avail_product=true
        for(let i=0;i<this.currentOrder.lines.length;i++)
        {
            if(this.currentOrder.lines[i].product_id.qty_available === 0){
                avail_product=false
                break;
            }
        }
        return avail_product;
    }
});

