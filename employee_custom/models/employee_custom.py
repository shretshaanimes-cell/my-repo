from odoo import models, fields

class EmployeeCustom(models.Model):
    _inherit = 'hr.employee'

    employee_id_number = fields.Char(string='Employee ID Number')
    department_code = fields.Char(string='Department Code')
    years_of_experience = fields.Integer(string='Years of Experience')
    performance_rating = fields.Selection([
        ('1', 'Poor'),
        ('2', 'Below Average'),
        ('3', 'Average'),
        ('4', 'Good'),
        ('5', 'Excellent'),
    ], string='Performance Rating')
    skills = fields.Text(string='Skills')
    certifications = fields.Text(string='Certifications')
    custom_notes = fields.Text(string='Additional Notes')