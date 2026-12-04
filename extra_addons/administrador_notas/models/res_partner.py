from odoo import models, fields

class ResPartner(models.Model):
    _inherit = 'res.partner'
    _order = 'email'

    is_teacher = fields.Boolean (String = 'Is Active', default=True)

