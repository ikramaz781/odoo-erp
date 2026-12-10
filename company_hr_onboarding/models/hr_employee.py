from odoo import Command, fields, models


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    onboarding_step_ids = fields.Many2many(
        'hr.onboarding.step',
        string='Onboarding Steps',
        default=lambda self: [Command.set(self.env['hr.onboarding.step'].search([]).ids)],
    )