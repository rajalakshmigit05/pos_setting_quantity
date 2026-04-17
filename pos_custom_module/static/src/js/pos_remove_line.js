
//import { useService } from "@web/static/src/core/utils/hooks";
import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";
import { patch } from "@web/core/utils/patch";
//import { usePos } from "@point_of_sale/static/src/app/hooks/pos_hook";
patch(PosOrderline.prototype, {
    setup() {
        super.setup();
//        this.pos = usePos();
//        this.numberBuffer = useService("number_buffer");
    },
    async clear_button_fun() {
//        this.numberBuffer.sendKey('Backspace');
//        this.numberBuffer.sendKey('Backspace');
         console.log("HIIIIII")
        return super.clear_button_fun()

    }
});
///home/cybrosys/odoo19/addons/point_of_sale/static/src/app/hooks/pos_hook.js