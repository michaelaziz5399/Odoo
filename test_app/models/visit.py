from odoo import models,fields,api
from odoo.exceptions import ValidationError
from datetime import date

class Visit(models.Model):
    _name = 'visit'

    # inherit field from res.users model
    user_id = fields.Many2one('res.users', string="Responsible User")

    # inherit fields from res.partner model

    partner_id=fields.Many2one('res.partner' ,
                               string="Partner Name" ,
                               required=True)
    partner_phone = fields.Char(
        string='Partner Phone',
        related='partner_id.phone')

    partner_email = fields.Char(
        string='Partner Email',
        related='partner_id.email')
    cancelled_by = fields.Many2one('res.users', readonly=True)

    #   visit fields

    visit_date=fields.Date(required=True)

    duration=fields.Float()
    notes=fields.Text()

    state=fields.Selection([
        ('planned','Planned'),
        ('confirm','Confirm'),
        ('done','Done'),
        ('cancel','Cancel')
    ], default="planned")


    # validation on visit_date field

    @api.constrains('visit_date')
    def _check_dates(self):
        for rec in self:
            if rec.visit_date <= date.today():
                raise ValidationError("Visit Date cannot be in the past!")


    #    status methods

    def action_confirm(self):
        for rec in self:
            rec.state='confirm'

    def action_done(self):
        for rec in self:
            rec.state='done'


    def action_cancel(self):
        for rec in self:
            rec.state='cancel'
            rec.cancelled_by=self.env.user
