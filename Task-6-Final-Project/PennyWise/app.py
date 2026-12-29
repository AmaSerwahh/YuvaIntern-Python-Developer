import os
from datetime import date
from decimal import Decimal, InvalidOperation

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for
from sqlalchemy import func

load_dotenv()

from extensions import db


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY", "dev-only-change-this-key")
    database_url = os.getenv("DATABASE_URL", "sqlite:///pennywise.db")
    if database_url.startswith("postgres://"):
        database_url = database_url.replace("postgres://", "postgresql://", 1)
    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from models import Transaction

    @app.context_processor
    def inject_today():
        return {"today": date.today().isoformat()}

    @app.get("/")
    def dashboard():
        income = db.session.query(func.coalesce(func.sum(Transaction.amount), 0)).filter_by(transaction_type="Income").scalar()
        expenses = db.session.query(func.coalesce(func.sum(Transaction.amount), 0)).filter_by(transaction_type="Expense").scalar()
        recent_transactions = Transaction.query.order_by(Transaction.transaction_date.desc(), Transaction.id.desc()).limit(6).all()
        return render_template(
            "dashboard.html",
            income=Decimal(income),
            expenses=Decimal(expenses),
            balance=Decimal(income) - Decimal(expenses),
            recent_transactions=recent_transactions,
        )

    @app.get("/transactions")
    def transactions():
        all_transactions = Transaction.query.order_by(Transaction.transaction_date.desc(), Transaction.id.desc()).all()
        return render_template("transactions.html", transactions=all_transactions)

    @app.route("/transactions/new", methods=["GET", "POST"])
    def new_transaction():
        if request.method == "POST":
            transaction, error = build_transaction_from_form()
            if error:
                flash(error, "error")
            else:
                db.session.add(transaction)
                db.session.commit()
                flash("Transaction added successfully.", "success")
                return redirect(url_for("transactions"))
        return render_template("transaction_form.html", page_title="Add transaction", transaction=None)

    @app.route("/transactions/<int:transaction_id>/edit", methods=["GET", "POST"])
    def edit_transaction(transaction_id):
        transaction = db.get_or_404(Transaction, transaction_id)
        if request.method == "POST":
            updated, error = build_transaction_from_form()
            if error:
                flash(error, "error")
            else:
                transaction.transaction_type = updated.transaction_type
                transaction.amount = updated.amount
                transaction.category = updated.category
                transaction.description = updated.description
                transaction.transaction_date = updated.transaction_date
                db.session.commit()
                flash("Transaction updated successfully.", "success")
                return redirect(url_for("transactions"))
        return render_template("transaction_form.html", page_title="Edit transaction", transaction=transaction)

    @app.post("/transactions/<int:transaction_id>/delete")
    def delete_transaction(transaction_id):
        transaction = db.get_or_404(Transaction, transaction_id)
        db.session.delete(transaction)
        db.session.commit()
        flash("Transaction deleted.", "success")
        return redirect(url_for("transactions"))

    def build_transaction_from_form():
        transaction_type = request.form.get("transaction_type", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()
        amount_text = request.form.get("amount", "").strip()
        date_text = request.form.get("transaction_date", "").strip()

        if transaction_type not in {"Income", "Expense"}:
            return None, "Choose either Income or Expense."
        if not category:
            return None, "Please choose a category."
        try:
            amount = Decimal(amount_text).quantize(Decimal("0.01"))
        except (InvalidOperation, ValueError):
            return None, "Enter a valid amount."
        if amount <= 0:
            return None, "Amount must be greater than zero."
        try:
            transaction_date = date.fromisoformat(date_text)
        except ValueError:
            return None, "Choose a valid transaction date."

        return Transaction(
            transaction_type=transaction_type,
            amount=amount,
            category=category,
            description=description,
            transaction_date=transaction_date,
        ), None

    @app.cli.command("init-db")
    def init_db():
        """Create the database tables."""
        with app.app_context():
            db.create_all()
        print("PennyWise database tables created.")

    return app


app = create_app()

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
