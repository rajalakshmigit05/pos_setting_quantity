
import { patch } from "@web/core/utils/patch";
import { _t } from "@web/core/l10n/translation";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";


patch(ControlButtons.prototype, {

    async onClearLines() {
        var order = this.pos.getOrder();
        var lines = order.lines;
        for(let i=0;i<lines.length;i++){
        if (lines[i].displayPrice>1000) {
            this.dialog.add(AlertDialog, {
                    title: _t("order line price greater than 1000!!"),
                    body: _t(
                        "order line price greater than 1000!!"
                    ),
                });
                return;
        }
        }
            order.lines=[]
    }
})