from odoo import models, fields, api
from odoo.exceptions import ValidationError


class CandleProductionBatch(models.Model):
    _name = 'candle.production.batch'
    _description = 'Candle Production Batch'

    candle_id = fields.Many2one('candle.product', string='Candle', required=True)
    quantity_produced = fields.Integer(string='Quantity Produced', required=True)
    production_date = fields.Date(string='Production Date', default=fields.Date.context_today)

    @api.constrains('quantity_produced')
    def _check_quantity_produced(self):
        for record in self:
            if record.quantity_produced <= 0:
                raise ValidationError('Quantity produced must be greater than zero!')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('quantity_produced', 0) <= 0:
                raise ValidationError('Quantity produced must be greater than zero!')

        records = super().create(vals_list)

        for record in records:
            candle = record.candle_id
            qty = record.quantity_produced

            for line in candle.recipe_line_ids:
                needed = line.quantity_needed * qty
                if line.material_id.quantity_in_stock < needed:
                    raise ValidationError(
                        'Not enough stock for %s. Needed: %s, Available: %s'
                        % (line.material_id.name, needed, line.material_id.quantity_in_stock)
                    )

            for line in candle.recipe_line_ids:
                needed = line.quantity_needed * qty
                line.material_id.quantity_in_stock -= needed

        return records