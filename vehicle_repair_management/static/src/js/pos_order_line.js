/** @odoo-module */
import { usePos } from "@point_of_sale/app/store/pos_hook";
import { Component } from "@owl/core";

export class PosOrderLine extends Component {
    setup() {
        super.setup();
        this.pos = usePos();
    }

    getCustomModelData() {
        const customRecords = this.pos.db.all('product.template');

        if (customRecords && customRecords.length > 0) {
            const firstRecord = customRecords[0];
            console.log("Age field value:", firstRecord.owner_id);
            console.log(firstRecord.owner_id)
            return firstRecord.owner_id;
        }
        return null;
    }
}
