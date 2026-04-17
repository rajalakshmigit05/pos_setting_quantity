import { _t } from "@web/core/l10n/translation";
import { NumberPopup } from "@point_of_sale/app/components/popups/number_popup/number_popup";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import { patch } from "@web/core/utils/patch";
import { PaymentScreen } from "@point_of_sale/app/screens/payment_screen/payment_screen";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";

patch(PaymentScreen.prototype, {

    async validateOrder(isForceValidate) {

        var limit = this.pos.config.discount_limit;
        var sum=0;
            for (let i = 0; i < this.currentOrder['_prices']['original']['baseLines'].length; i++) {
                sum+=this.currentOrder['_prices']['original']['baseLines'][i]['tax_details']['discount_amount']
                }
            if (limit>sum) {
                this.pos.config.discount_limit-=sum
                }
                await super.validateOrder(...arguments);
                }
})

