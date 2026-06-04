from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import datetime, timedelta


class Attendance(models.Model):
    _name = 'om.attendance'
    _description = 'Chấm Công'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'check_in desc'

    employee_id = fields.Many2one('om.employee', 'Nhân Viên', required=True, index=True)
    check_in = fields.Datetime('Vào Làm', required=True)
    check_out = fields.Datetime('Tan Làm')
    worked_hours = fields.Float('Giờ Làm Việc', compute='_compute_worked_hours', store=True)
    status = fields.Selection([
        ('present', 'Có Mặt'),
        ('absent', 'Vắng Mặt'),
        ('late', 'Đi Muộn'),
        ('half_day', 'Nửa Ngày'),
        ('on_leave', 'Đang Nghỉ')
    ], 'Trạng Thái', default='present', tracking=True)
    
    notes = fields.Text('Ghi Chú')
    active = fields.Boolean('Hoạt Động', default=True)
    company_id = fields.Many2one('res.company', 'Công Ty', default=lambda self: self.env.company)

    @api.depends('check_in', 'check_out')
    def _compute_worked_hours(self):
        for rec in self:
            if rec.check_in and rec.check_out:
                delta = rec.check_out - rec.check_in
                rec.worked_hours = delta.total_seconds() / 3600.0
            else:
                rec.worked_hours = 0.0

    @api.constrains('check_in', 'check_out')
    def _check_times(self):
        for rec in self:
            if rec.check_out and rec.check_out < rec.check_in:
                raise ValidationError('Giờ tan làm phải sau giờ vào làm!')

    def action_check_out(self):
        self.write({'check_out': datetime.now()})

    @api.model
    def get_today_attendance(self, employee_id):
        today = fields.Date.today()
        return self.search([
            ('employee_id', '=', employee_id),
            ('check_in', '>=', f"{today} 00:00:00"),
            ('check_in', '<=', f"{today} 23:59:59")
        ], limit=1)

    _sql_constraints = [
        ('unique_checkin', 'unique(employee_id, check_in)', 'Nhân viên chỉ có thể chấm công một lần trong cùng một thời điểm!')
    ]
