from odoo import api, fields, models


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    product_reference = fields.Char(
        string='Product Reference',
        compute='_compute_product_reference',
        store=True,
        readonly=False,
        precompute=True,
        help="Filled automatically from the product's Internal Reference when a "
             "product is selected. You can overwrite it, for example with the "
             "customer's own part number.",
    )

    @api.depends('product_id', 'product_template_id')
    def _compute_product_reference(self):
        for line in self:
            line.product_reference = (
                line.product_id.default_code
                or line.product_template_id.default_code
                or False
            )
