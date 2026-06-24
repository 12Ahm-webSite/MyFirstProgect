from odoo import models, fields


class CandleRawMaterial(models.Model):
    _name = 'candle.raw.material'
    _description = 'Candle Raw Material'

    name = fields.Char(string='Material Name', required=True)
    unit_of_measure = fields.Char(string='Unit of Measure', help='e.g. gram, ml, piece')
    cost_per_unit = fields.Float(string='Cost per Unit')
    quantity_in_stock = fields.Float(string='Quantity in Stock', default=0.0)