from odoo import fields, models


class HrOnboardingStep(models.Model):
    _name = 'hr.onboarding.step'
    _description = 'Onboarding Step'
    _order = 'sequence, id'

    name = fields.Char(string='Step', required=True)
    description = fields.Text()
    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True)