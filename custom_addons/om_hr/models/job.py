from odoo import models, fields


class Job(models.Model):
    _name = 'om.job'
    _description = 'Vị Trí Công Việc'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char('Chức Danh', required=True)
    department_id = fields.Many2one('om.department', 'Phòng Ban', required=True)
    description = fields.Text('Mô Tả Công Việc')
    requirements = fields.Text('Yêu Cầu Công Việc')
    salary_from = fields.Float('Lương Từ')
    salary_to = fields.Float('Lương Đến')
    active = fields.Boolean('Hoạt Động', default=True)
    company_id = fields.Many2one('res.company', 'Công Ty', default=lambda self: self.env.company)
    
    employee_ids = fields.One2many('om.employee', 'job_id', 'Nhân Viên')
    employee_count = fields.Integer('Tổng Nhân Viên', compute='_compute_employee_count')

    def _compute_employee_count(self):
        for rec in self:
            rec.employee_count = len(rec.employee_ids)
