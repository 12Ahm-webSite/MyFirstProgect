from odoo import models, fields, api


class CandleRecipeLine(models.Model):
    _name = 'candle.recipe.line'
    _description = 'Candle Recipe Line'

    candle_id = fields.Many2one('candle.product', string='Candle', required=True, ondelete='cascade')
    material_id = fields.Many2one('candle.raw.material', string='Raw Material', required=True)
    quantity_needed = fields.Float(string='Quantity Needed', required=True)
    subtotal = fields.Float(string='Subtotal', compute='_compute_subtotal', store=True)

    @api.depends('quantity_needed', 'material_id.cost_per_unit')
    def _compute_subtotal(self):
        for line in self:
            line.subtotal = line.quantity_needed * line.material_id.cost_per_unit