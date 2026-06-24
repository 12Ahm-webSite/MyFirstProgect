from odoo import models, fields, api


class CandleProduct(models.Model):
    _name = 'candle.product'
    _description = 'Candle Product'

    name = fields.Char(string='Candle Name', required=True)
    scent = fields.Char(string='Scent')
    recipe_line_ids = fields.One2many('candle.recipe.line', 'candle_id', string='Recipe')
    total_cost = fields.Float(string='Total Cost', compute='_compute_total_cost', store=True)
    sale_product_id = fields.Many2one('product.template', string='Sale Product', readonly=True)

    @api.depends('recipe_line_ids.subtotal')
    def _compute_total_cost(self):
        for candle in self:
            candle.total_cost = sum(candle.recipe_line_ids.mapped('subtotal'))

    @api.model_create_multi
    def create(self, vals_list):
        candles = super().create(vals_list)
        for candle in candles:
            product = self.env['product.template'].create({
                'name': candle.name,
                'list_price': candle.total_cost,
                'sale_ok': True,
            })
            candle.sale_product_id = product.id
        return candles