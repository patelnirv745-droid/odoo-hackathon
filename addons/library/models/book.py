from odoo import api, fields, models
from odoo.exceptions import ValidationError

class Book(models.Model):
    _name = "library.book"
    _description = "Book"

    name = fields.Char(required=True)
    author = fields.Char(required=True)
    copies = fields.Integer(default=1)
    state = fields.Selection(
        [("available", "Available"), ("issued", "Issued")],
        default="available", required=True)
    member_id = fields.Many2one("library.member", string="Borrowed By")

    @api.constrains("copies")
    def _check_copies(self):
        for book in self:
            if book.copies < 0:
                raise ValidationError("Copies cannot be negative.")

    def action_toggle(self):
        for book in self:
            if book.state == "available":
                if not book.member_id:
                    raise ValidationError("Select a member first.")
                book.state = "issued"
            else:
                book.state = "available"
                book.member_id = False
