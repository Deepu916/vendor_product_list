# -*- coding: utf-8 -*-
"""Purchase Order Line Inheritance"""
from odoo import fields, models,api


class PurchaseOrderLine(models.Model):
    """Purchase Order Line Inherit"""
    _inherit = "purchase.order.line"

    is_vendor_products = fields.Boolean(string="Vendor Product",
                                        related="order_id.is_vendor_products")
    product_domain = fields.Char(string="Product Domain",
                                 compute="_compute_product_domain")

    @api.depends('is_vendor_products', 'partner_id')
    def _compute_product_domain(self):
        """Computing the domain for product_id"""
        for order in self:
            domain = [('purchase_ok', '=', True)]
            if order.is_vendor_products and order.partner_id:
                domain += [('seller_ids.partner_id', '=', order.partner_id.id)]
            order.product_domain = domain