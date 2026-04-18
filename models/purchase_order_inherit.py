# -*- coding: utf-8 -*-
from odoo import  fields, models,api


class PurchaseOrderInherit(models.Model):
    _inherit = "purchase.order"

    is_vendor_products = fields.Boolean(string="Vendor Products")
    @api.onchange("is_vendor_products")
    def _onchange(self):
        vendor_products = []
        sample = self.env['product.supplierinfo'].search([])
        if self.is_vendor_products:
            for id in sample:
                if id.partner_id == self.partner_id:
                 vendor_products.append(id.product_tmpl_id.id)
        print(vendor_products)
