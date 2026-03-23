/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.vehicleCarousel = publicWidget.Widget.extend({
     selector: '#vehicleCarousel',
     start: function () {
         const carousel = document.querySelector('#vehicleCarousel');
         if (carousel) {
             new bootstrap.Carousel(carousel, {
                 interval: 3000,
                 ride: 'carousel',
                 pause: false,
                 wrap: true
             });
         }
     },
 });
