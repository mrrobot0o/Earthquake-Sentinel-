from tinydb import TinyDB, Query
from earthquake_sentinel.config import settings

db = TinyDB(settings.db_path)
q = Query()

class QuakeStore:
    @staticmethod
    def upsert_bulk(records):
        for rec in records:
            db.upsert(rec, q.id == rec["id"])
    @staticmethod
    def fetch(**filters):
        res = db.all()
        if "min_mag" in filters:
            res = [r for r in res if r["mag"] >= filters["min_mag"]]
        if "bbox" in filters:
            w,s,e,n = filters["bbox"]
            res = [r for r in res if w <= r["longitude"] <= e and s <= r["latitude"] <= n]
        return res
