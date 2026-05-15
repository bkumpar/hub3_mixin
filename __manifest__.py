# -*- coding: utf-8 -*-
# © 2026 Boris Kumpar. All rights reserved.
# License OPL-1 (https://www.odoo.com/documentation/user/licence.html)
{
    'name': 'HUB-3 Mixin',
    'summary': 'Abstract mixin for HUB-3 PDF417 barcode generation',
    'description': """
        HUB-3 Mixin
        ===========
        Provides a reusable abstract Odoo model (hub3.mixin) that any module
        can inherit to generate Croatian HUB-3 compliant PDF417 barcodes at runtime.

        Usage:
            _inherit = ['your.model', 'hub3.mixin']

        Then call:
            barcode_base64 = self._generate_hub3_barcode(
                amount=1234.56,
                payer_name='...', payer_address='...', payer_city='...',
                receiver_name='...', receiver_address='...', receiver_city='...',
                receiver_iban='...', model='HR00', reference_number='...',
                purpose_code='TAXS', payment_description='...',
                currency='EUR',
            )
    """,
    'license': 'OPL-1',
    'author': 'Boris Kumpar',
    'website': 'https://github.com/bkumpar',
    'category': 'Technical',
    'version': '16.0.1.0.0',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
    ],
    'external_dependencies': {
        'python': ['pdf417gen', 'Pillow'],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}
