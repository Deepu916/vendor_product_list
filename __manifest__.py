# -*- coding: utf-8 -*-
{
    'name': 'Vendor Product List',
    'version': '19.0.0.1.0',
    'summary': 'Vendor Product List',
    'application': True,
    'depends': ['purchase','product'],
    'data': [
        'security/ir.model.access.csv',
        'views/purchase_order_inherit_views.xml',
    ],
    'sequence': 0

}
