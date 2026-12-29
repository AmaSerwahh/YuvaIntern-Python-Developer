from datetime import date
from extensions import db


class Transaction(db.Model):
    __tablename__ = "transactions"

    id = db.Column(db.Integer, primary_key=True)
    transaction_type = db.Column(db.String(10), nullable=False)
    amount = db.Column(db.Numeric(12, 2), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(255), nullable=True)
    transaction_date = db.Column(
        db.Date,
        nullable=False,
        default=date.today
    )

    def __repr__(self):
        return f"<Transaction {self.id}: {self.transaction_type} {self.amount}>"