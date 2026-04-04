# -*- coding: utf-8 -*-
from odoo import fields, models, api
from odoo.exceptions import ValidationError


class ProjectTask(models.Model):
    _inherit = 'project.task'

    hours_per_day = fields.Float(string='Hours per Day')

    @api.constrains('hours_per_day')
    def _onchange_hours_per_day(self):
        if self.hours_per_day > 24:
            raise ValidationError('Maximum hours per day is 24')
        print(self.hours_per_day)
        date_time = {}
        for record in self:
            for timesheet in record.timesheet_ids:
                print(timesheet)
                if timesheet.date not in date_time:
                    date_time[timesheet.date] = timesheet.unit_amount
                else:
                    date_time[timesheet.date] += timesheet.unit_amount
        print(date_time)
        for x in date_time.values():
            if x > self.hours_per_day:
                raise ValidationError('Maximum hours per day is reached')

