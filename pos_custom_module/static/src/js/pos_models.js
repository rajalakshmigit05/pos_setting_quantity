import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";
import { patch } from "@web/core/utils/patch";
//import { useService } from "@web/core/utils/hooks";
//import { usePos } from "@point_of_sale/app/hooks/pos_hook";

patch(PosOrderline.prototype, {

    setup() {
        super.setup(...arguments);
        if (this.product_id && this.product_id.owner_id) {
            this.owner_id = this.product_id.owner_id.name;
//            this.pos = usePos();
//            this.numberBuffer = useService("number_buffer");
        }
        this.discount_limit = this.config.discount_limit;
        return super.setup(...arguments)
    },
//        async onClearLines() {
//        var order = this.pos.getOrder();
//        var lines = order.lines;
//        if (lines) {
//            console.log(lines)
//            order.lines=[]
//        }
//    }

        onClickMessage() {
        this.dialog.add(ConfirmationDialog, {
            body: _t("Your custom Message is here"),
            confirmLabel: _t("Confirm"),
        });
    },
});


///** @odoo-module **/
//
//import { Orderline } from "@point_of_sale/app/generic_components/orderline/orderline";
//import { patch } from "@web/core/utils/patch";
//
//patch(Orderline.prototype, {
//    /**
//     * @param {MouseEvent} ev
//     */
//    clear_button_fun(ev) {
//        // Stop the event from bubbling up to the line selection
//        ev.stopPropagation();
//
//        // Access the line through props
//        const line = this.props.line;
//        if (line && line.order) {
//            line.order.remove_orderline(line);
//        }
//    }
//});
