from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    customer_po = fields.Char(
        string='Customer PO',
        copy=False,
        index=True,
        tracking=True,
        help="The purchase order number given by the customer.",
    )
