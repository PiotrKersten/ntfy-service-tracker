from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime, timedelta


import psycopg

from config import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD


@dataclass
class Alert:
    id: int
    location_name: str
    charger_brand: str
    device_name: str
    short_message: str
    message: str
    created_at: object 


class AlertRepository:
    """Fetches alerts from the database."""

    def __init__(
        self,
        host: str = DB_HOST,
        port: int = DB_PORT,
        dbname: str = DB_NAME,
        user: str = DB_USER,
        password: str = DB_PASSWORD,
    ):
        self._host = host
        self._port = port
        self._dbname = dbname
        self._user = user
        self._password = password

    def db_connect(self) -> psycopg.Connection:
        return psycopg.connect(
            host=self._host,
            port=self._port,
            dbname=self._dbname,
            user=self._user,
            password=self._password,
        )

    def get_alert(self, alert_id: int) -> Optional[Alert]:
        with self.db_connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT
                        a.id,
                        COALESCE(a.location_name, '') AS location_name,
                        CASE
                            WHEN a.data_source_id = 10 THEN 'Kempower'
                            WHEN a.data_source_id = 20 THEN 'Chargesight'
                            ELSE ''
                        END AS charger_brand,
                        COALESCE(a.device_name, '') AS device_name,
                        COALESCE(a.short_message, '') AS short_message,
                        COALESCE(a.message, '') AS message,
                        a.created_at
                    FROM public.alert_view a
                    WHERE a.id = %s
                    """,
                    (alert_id,),
                )
                row = cur.fetchone()
        if not row:
            return None
        return Alert(
            id=row[0],
            location_name=row[1],
            charger_brand=row[2],
            device_name=row[3],
            short_message=row[4],
            message=row[5],
            created_at=row[6],
        )
    
    def get_new_alerts(self) -> List[Alert]:
        with self.db_connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT id, location_name, charger_brand, device_name, short_message, message, created_at FROM alert_view WHERE created_at > %s
                    """,
                    (datetime.now() - timedelta(hours=1),),
                )
                rows = cur.fetchall()
        return [Alert(
            id=row[0],
            location_name=row[1],
            charger_brand=row[2],
            device_name=row[3],
            short_message=row[4],
            message=row[5],
            created_at=row[6],
        ) for row in rows]
    

