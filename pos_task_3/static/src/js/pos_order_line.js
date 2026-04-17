import { Orderline } from "@point_of_sale/app/components/orderline/orderline";
import { patch } from "@web/core/utils/patch";


patch(Orderline.prototype, {

    onClickRemove() {

        var lines=this.line
        var order = lines.order_id;
        order.removeOrderline(lines);
    }

});

