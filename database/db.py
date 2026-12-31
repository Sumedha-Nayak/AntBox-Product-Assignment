
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "verifyflow.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    with get_connection() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_number TEXT NOT NULL UNIQUE,
            vendor TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT DEFAULT 'INR',
            po_amount REAL,
            tax REAL,
            invoice_date TEXT,
            status TEXT DEFAULT 'Needs Review',
            confidence INTEGER DEFAULT 0,
            risk_level TEXT DEFAULT 'Medium',
            scenario TEXT DEFAULT 'Uploaded',
            source_file TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_number TEXT,
            action TEXT NOT NULL,
            details TEXT,
            reviewer TEXT DEFAULT 'Finance Manager',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS corrections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_number TEXT,
            field_name TEXT,
            original_value TEXT,
            corrected_value TEXT,
            remember_correction INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS purchase_orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            po_number TEXT UNIQUE,
            vendor TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT DEFAULT 'INR',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        """)

        columns = {
            row["name"]
            for row in conn.execute("PRAGMA table_info(invoices)")
        }

        additions = {
            "po_amount": "REAL",
            "tax": "REAL",
            "invoice_date": "TEXT",
            "scenario": "TEXT DEFAULT 'Uploaded'",
            "source_file": "TEXT",
            "updated_at": "TEXT",
            "subtotal": "REAL",
            "po_number": "TEXT",
            "incomplete_items": "TEXT"
        }

        for column, definition in additions.items():
            if column not in columns:
                conn.execute(
                    f"ALTER TABLE invoices ADD COLUMN {column} {definition}"
                )


def save_invoice(invoice):
    with get_connection() as conn:
        conn.execute("""
        INSERT INTO invoices (
            invoice_number, vendor, amount, currency,
            po_amount, tax, invoice_date, status,
            confidence, risk_level, scenario, source_file,
            subtotal, po_number, incomplete_items
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(invoice_number) DO UPDATE SET
            vendor=excluded.vendor,
            amount=excluded.amount,
            currency=excluded.currency,
            po_amount=excluded.po_amount,
            tax=excluded.tax,
            invoice_date=excluded.invoice_date,
            status=excluded.status,
            confidence=excluded.confidence,
            risk_level=excluded.risk_level,
            scenario=excluded.scenario,
            source_file=excluded.source_file,
            subtotal=excluded.subtotal,
            po_number=excluded.po_number,
            incomplete_items=excluded.incomplete_items,
            updated_at=CURRENT_TIMESTAMP
        """, (
            invoice["invoice_number"],
            invoice["vendor"],
            float(invoice["amount"]),
            invoice.get("currency", "INR"),
            invoice.get("po_amount"),
            invoice.get("tax"),
            invoice.get("invoice_date"),
            invoice.get("status", "Needs Review"),
            invoice.get("confidence", 0),
            invoice.get("risk_level", "Medium"),
            invoice.get("scenario", "Uploaded"),
            invoice.get("source_file"),
            invoice.get("subtotal"),
            invoice.get("po_number"),
            invoice.get("incomplete_items")
        ))


def get_invoices():
    with get_connection() as conn:
        return [
            dict(row)
            for row in conn.execute(
                "SELECT * FROM invoices ORDER BY id DESC"
            ).fetchall()
        ]


def get_invoice(invoice_number):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM invoices WHERE invoice_number = ?",
            (invoice_number,)
        ).fetchone()
        return dict(row) if row else None


def update_invoice(invoice_number, **fields):
    allowed = {
        "vendor", "amount", "currency", "po_amount",
        "tax", "invoice_date", "status",
        "confidence", "risk_level", "scenario"
    }

    updates = {
        key: value for key, value in fields.items()
        if key in allowed
    }

    if not updates:
        return

    assignments = ", ".join(
        f"{key} = ?" for key in updates
    )

    values = list(updates.values())
    values.extend([invoice_number])

    with get_connection() as conn:
        conn.execute(
            f"""UPDATE invoices SET {assignments},
                updated_at=CURRENT_TIMESTAMP
                WHERE invoice_number = ?""",
            values
        )


def add_audit_log(invoice_number, action, details):
    with get_connection() as conn:
        conn.execute("""
        INSERT INTO audit_logs
        (invoice_number, action, details)
        VALUES (?, ?, ?)
        """, (invoice_number, action, details))


def get_audit_logs():
    with get_connection() as conn:
        return [
            dict(row)
            for row in conn.execute(
                "SELECT * FROM audit_logs ORDER BY id DESC"
            ).fetchall()
        ]


def save_correction(
    invoice_number,
    field_name,
    original_value,
    corrected_value,
    remember=False
):
    with get_connection() as conn:
        conn.execute("""
        INSERT INTO corrections (
            invoice_number, field_name, original_value,
            corrected_value, remember_correction
        )
        VALUES (?, ?, ?, ?, ?)
        """, (
            invoice_number,
            field_name,
            str(original_value),
            str(corrected_value),
            int(remember)
        ))


def get_remembered_corrections():
    with get_connection() as conn:
        return [
            dict(row)
            for row in conn.execute("""
                SELECT field_name, original_value, corrected_value
                FROM corrections
                WHERE remember_correction = 1
                ORDER BY id DESC
            """).fetchall()
        ]


def save_purchase_order(po_number, vendor, amount, currency="INR"):
    with get_connection() as conn:
        conn.execute("""
        INSERT INTO purchase_orders (po_number, vendor, amount, currency)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(po_number) DO UPDATE SET
            vendor=excluded.vendor,
            amount=excluded.amount,
            currency=excluded.currency
        """, (po_number, vendor, amount, currency))


def get_purchase_orders():
    with get_connection() as conn:
        return [
            dict(row)
            for row in conn.execute(
                "SELECT * FROM purchase_orders ORDER BY id DESC"
            ).fetchall()
        ]
