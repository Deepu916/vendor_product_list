# -*- coding: utf-8 -*-
"""Purchase Order Inherit"""
from odoo import  fields, models,api


class PurchaseOrder(models.Model):
    """Purchase Order Inherit"""
    _inherit = "purchase.order"

    is_vendor_products = fields.Boolean(string="Vendor Products Only")
