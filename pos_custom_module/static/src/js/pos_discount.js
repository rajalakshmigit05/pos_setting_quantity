import { _t } from "@web/core/l10n/translation";
import { NumberPopup } from "@point_of_sale/app/components/popups/number_popup/number_popup";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import { patch } from "@web/core/utils/patch";
import { makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { SelectionPopup } from "@point_of_sale/app/components/popups/selection_popup/selection_popup";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";

patch(PosStore.prototype, {
    async pay() {
        var limit = this.config.discount_limit;
        var sum=0;
            for (let i = 0; i < this.getOrder()['_prices']['original']['baseLines'].length; i++) {
                sum+=this.getOrder()['_prices']['original']['baseLines'][i]['tax_details']['discount_amount']
                }
            if (limit<sum) {
                this.dialog.add(AlertDialog, {
                    title: _t("Discount Limit Exceeded"),
                    body: _t(
                        `Total discount - ${sum} exceeds allowed limit ${limit}!!!!`
                    ),
                });
                return;
            }


        return super.pay(...arguments);
    },


});



