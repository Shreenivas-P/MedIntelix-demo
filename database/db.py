import sqlite3
from contextlib import contextmanager
from pathlib import Path

from config import DATABASE_PATH


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_database():
    Path(DATABASE_PATH).parent.mkdir(parents=True, exist_ok=True)
    with get_connection() as connection:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS reports (
                report_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                filename TEXT NOT NULL,
                upload_date TEXT NOT NULL,
                extracted_text TEXT,
                analysis_summary TEXT,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            );
            CREATE TABLE IF NOT EXISTS medical_values (
                value_id INTEGER PRIMARY KEY AUTOINCREMENT,
                report_id INTEGER NOT NULL,
                test_name TEXT,
                result TEXT,
                unit TEXT,
                reference_range TEXT,
                status TEXT,
                FOREIGN KEY (report_id) REFERENCES reports(report_id) ON DELETE CASCADE
            );
            CREATE TABLE IF NOT EXISTS chat_history (
                chat_id INTEGER PRIMARY KEY AUTOINCREMENT,
                report_id INTEGER,
                user_message TEXT NOT NULL,
                ai_response TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (report_id) REFERENCES reports(report_id) ON DELETE CASCADE
            );
            """
        )


def save_report(filename, extracted_text, analysis_summary, medical_values):
    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO reports (filename, upload_date, extracted_text, analysis_summary) VALUES (?, ?, ?, ?)",
            (filename, __import__("datetime").datetime.now().isoformat(), extracted_text, analysis_summary),
        )
        report_id = cursor.lastrowid
        for value in medical_values:
            connection.execute(
                """
                INSERT INTO medical_values
                (report_id, test_name, result, unit, reference_range, status)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    report_id,
                    value.get("test_name"),
                    str(value.get("result")) if value.get("result") is not None else None,
                    value.get("unit"),
                    value.get("reference_range"),
                    value.get("status"),
                ),
            )
        return report_id


def get_report_history():
    with get_connection() as connection:
        reports = connection.execute(
            "SELECT * FROM reports ORDER BY upload_date DESC"
        ).fetchall()
        return [dict(report) for report in reports]


def get_report(report_id):
    with get_connection() as connection:
        report = connection.execute(
            "SELECT * FROM reports WHERE report_id = ?", (report_id,)
        ).fetchone()
        if not report:
            return None
        result = dict(report)
        result["medical_values"] = [
            dict(row)
            for row in connection.execute(
                "SELECT * FROM medical_values WHERE report_id = ?", (report_id,)
            ).fetchall()
        ]
        result["chat_history"] = [
            dict(row)
            for row in connection.execute(
                "SELECT * FROM chat_history WHERE report_id = ? ORDER BY created_at",
                (report_id,),
            ).fetchall()
        ]
        return result


def delete_report(report_id):
    with get_connection() as connection:
        connection.execute("DELETE FROM chat_history WHERE report_id = ?", (report_id,))
        connection.execute("DELETE FROM medical_values WHERE report_id = ?", (report_id,))
        connection.execute("DELETE FROM reports WHERE report_id = ?", (report_id,))


def save_chat(report_id, user_message, ai_response):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO chat_history (report_id, user_message, ai_response, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (report_id, user_message, ai_response, __import__("datetime").datetime.now().isoformat()),
        )
