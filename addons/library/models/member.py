from odoo import fields, models

class Member(models.Model):
    _name = "library.member"
    _description = "Member"

    name = fields.Char(required=True)
    phone = fields.Char()
    book_ids = fields.One2many("library.book", "member_id", string="Borrowed Books")
