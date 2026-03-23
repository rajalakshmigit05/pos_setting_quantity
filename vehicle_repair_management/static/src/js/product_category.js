/** @odoo-module */
import { renderToFragment } from "@web/core/utils/render";
import publicWidget from "@web/legacy/js/public/public_widget";
import { rpc } from "@web/core/network/rpc";


function _chunk(array, size) {
    const result = [];
    for (let i = 0; i < array.length; i += size) {
        result.push(array.slice(i, i + size));
    }
    return result;
}

publicWidget.registry.get_product_tab = publicWidget.Widget.extend({
    selector: '.categories_section',

    async start() {
        const result = await this._super(...arguments);
        const chunkData = await rpc('/get_product_categories', {});

        if (chunkData && chunkData.categories && chunkData.categories.length > 0) {

            const groupedCategories = _chunk(chunkData.categories, 4);


            this.$el.html(renderToFragment('dynamic_snippet.category_data', {

                chunkData: { categories: groupedCategories }
            }));
            setTimeout(() => {
                const carouselEl = document.querySelector('#vehicleCarousel');
                console.log(carouselEl)
                if (carouselEl) {
                    console.log("GGGG")
                    new window.bootstrap.Carousel(carouselEl, {
                        interval: 5000,
                        ride: 'carousel',
                        wrap: true
                    });
                }
            }, 100);
        }
        return result;
    },

   });