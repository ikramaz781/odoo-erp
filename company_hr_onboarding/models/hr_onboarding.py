from odoo import api, fields, models


class HrOnboarding(models.Model):
    _name = 'hr.onboarding'
    _description = 'Employee Onboarding'
    _inherit = ['mail.thread']
    _rec_name = 'employee_id'

    employee_id = fields.Many2one('hr.employee', required=True, tracking=True)
    start_date = fields.Date(default=fields.Date.context_today)
    state = fields.Selection(
        [('draft', 'Draft'), ('in_progress', 'In Progress'), ('done', 'Done')],
        default='draft', tracking=True,
    )
    task_ids = fields.One2many('hr.onboarding.task', 'onboarding_id', string='Tasks')
    progress = fields.Float(compute='_compute_progress', string='Progress (%)')

    @api.depends('task_ids.done')
    def _compute_progress(self):
        for rec in self:
            total = len(rec.task_ids)
            done = len(rec.task_ids.filtered('done'))
            rec.progress = 100.0 * done / total if total else 0.0

    def action_start(self):
        self.write({'state': 'in_progress'})

    def action_done(self):
        self.write({'state': 'done'})


class HrOnboardingTask(models.Model):
    _name = 'hr.onboarding.task'
    _description = 'Onboarding Task'

    name = fields.Char(required=True)
    onboarding_id = fields.Many2one('hr.onboarding', ondelete='cascade')
    responsible_id = fields.Many2one('res.users', string='Responsible')
    deadline = fields.Date()
    done = fields.Boolean()