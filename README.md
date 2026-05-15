# hub3_mixin

Odoo 16 abstract mixin for generating Croatian **HUB-3** compliant **PDF417** barcodes at runtime.

## Purpose

HUB-3 is the Croatian standard for structured payment slips. This module provides a reusable `hub3.mixin` abstract model so any Odoo module can generate HUB-3 barcodes without duplicating logic.

## Dependencies

Python packages (install on Odoo server):
```bash
pip install pdf417gen Pillow
```

## Usage

In your model:
```python
class YourModel(models.Model):
    _name = 'your.model'
    _inherit = ['your.model', 'hub3.mixin']
```

Then call:
```python
barcode_base64 = self._generate_hub3_barcode(
    amount=1234.56,
    payer_name='Ime Prezime',
    payer_address='Ulica 1',
    payer_city='10000 Zagreb',
    receiver_name='Naziv tvrtke',
    receiver_address='Ulica primatelja 1',
    receiver_city='10000 Zagreb',
    receiver_iban='HR1210010051863000160',
    model='HR00',
    reference_number='123-456-789',
    purpose_code='TAXS',
    payment_description='Porez na dohodak Q1 2026',
    currency='EUR',
)
```

Returns a **base64-encoded PNG string** ready to embed in Odoo reports or `fields.Binary`.

## HUB-3 Format Reference

| Line | Content            |
|------|--------------------|
| 1    | HRVHUB30           |
| 2    | Currency (EUR)     |
| 3    | Amount (%.2f)      |
| 4-6  | Payer name/address/city |
| 7-9  | Receiver name/address/city |
| 10   | Receiver IBAN      |
| 11   | Payment model (HR00) |
| 12   | Reference number   |
| 13   | Purpose code (TAXS/OTHR) |
| 14   | Payment description |
| 15-23| Empty padding      |

## License

OPL-1 © 2026 Boris Kumpar
