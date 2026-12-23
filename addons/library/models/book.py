from odoo import api, fields, models
from odoo.exceptions import ValidationError

class Book(models.Model):
    _name = "library.book"
    _description = "Book"

    name = fields.Char(required=True)
    author = fields.Char(required=True)
    copies = fields.Integer(default=1)

    @api.constrains("copies")
    def _check_copies(self):
        for book in self:
            if book.copies < 0:
                raise ValidationError("Copies cannot be negative.")
