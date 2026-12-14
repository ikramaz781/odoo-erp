from odoo import Command, api, fields, models


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    onboarding_ids = fields.One2many(
        'hr.employee.onboarding', 'employee_id', string='Onboarding',
        default=lambda self: [
            Command.create({'step_id': step.id})
            for step in self.env['hr.onboarding.step'].search([])
        ],
    )
    onboarding_progress = fields.Float(
        string='Onboarding Progress (%)', compute='_compute_onboarding_progress',
    )

    @api.depends('onboarding_ids.done')
    def _compute_onboarding_progress(self):
        for employee in self:
            total = len(employee.onboarding_ids)
            done = len(employee.onboarding_ids.filtered('done'))
            employee.onboarding_progress = 100.0 * done / total if total else 0.0