from odoo import Command, api, fields, models


class HrOnboardingStep(models.Model):
    _name = 'hr.onboarding.step'
    _description = 'Onboarding Step'
    _order = 'sequence, id'

    name = fields.Char(string='Step', required=True)
    description = fields.Text()
    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True)

    @api.model_create_multi
    def create(self, vals_list):
        steps = super().create(vals_list)
        employees = self.env['hr.employee'].with_context(active_test=False).search([])
        employees.write({
            'onboarding_ids': [Command.create({'step_id': step.id}) for step in steps],
        })
        return steps