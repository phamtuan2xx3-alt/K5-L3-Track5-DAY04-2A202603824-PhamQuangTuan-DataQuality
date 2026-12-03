import sqlite3
import unittest
from pathlib import Path
from labkit.dulieu import parse_rules, run_rule

class QualityRulesTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.db.executescript("""
        CREATE TABLE chuyen_di(chuyen_id TEXT, tai_xe_id TEXT, kenh TEXT, trang_thai TEXT, dat_luc TEXT, ket_thuc_luc TEXT, gia_cuoc_vnd INTEGER, ghi_nhan_luc TEXT, ma_khuyen_mai TEXT);
        CREATE TABLE thanh_toan(thanh_toan_id TEXT, chuyen_id TEXT, so_tien INTEGER, don_vi TEXT, trang_thai TEXT, thoi_diem TEXT);
        INSERT INTO chuyen_di VALUES ('CX90001','TX1234','ung_dung','hoan_thanh','2026-10-01 08:00','2026-10-01 08:30',64000,'2026-10-01 08:31',NULL);
        INSERT INTO chuyen_di VALUES ('CX90002','TX2345','doi_tac','hoan_thanh','2026-10-01 09:00','2026-10-01 09:30',0,'2026-10-01 09:31','FREE100');
        INSERT INTO chuyen_di VALUES ('CX90003',NULL,'doanh_nghiep','huy','2026-10-01 10:00',NULL,NULL,'2026-10-01 10:01',NULL);
        INSERT INTO thanh_toan VALUES ('TT90001','CX90001',64000,'VND','thanh_cong','2026-10-01 08:31');
        INSERT INTO thanh_toan VALUES ('TT90002','CX90002',0,'VND','thanh_cong','2026-10-01 09:31');
        """)
        self.rules = {r.code:r for r in parse_rules(Path('capstone/chat-luong/dq_rules.sql').read_text(encoding='utf-8'))}

    def tearDown(self):
        self.db.close()

    def value(self, code):
        self.assertIn(code,self.rules)
        value,error=run_rule(self.db,self.rules[code],'2026-10-02 06:00')
        self.assertEqual(error,'')
        return value

    def test_clean_free_trip_and_cancelled_trip_do_not_raise(self):
        self.assertGreaterEqual(len(self.rules),16)
        for code in self.rules:
            with self.subTest(code=code):self.assertEqual(self.value(code),0)

    def test_each_error_type_is_detected_with_unseen_ids_and_dates(self):
        changes={
        '01':"UPDATE chuyen_di SET gia_cuoc_vnd=NULL WHERE chuyen_id='CX90001'",
        '02':"UPDATE chuyen_di SET gia_cuoc_vnd=64 WHERE chuyen_id='CX90001'",
        '03':"UPDATE chuyen_di SET trang_thai=NULL WHERE chuyen_id='CX90001'",
        '04':"UPDATE chuyen_di SET trang_thai='hoan thanh' WHERE chuyen_id='CX90001'",
        '05':"UPDATE chuyen_di SET tai_xe_id=NULL WHERE chuyen_id='CX90001'",
        '06':"UPDATE chuyen_di SET tai_xe_id='TX1234-B' WHERE chuyen_id='CX90001'",
        '07':"UPDATE chuyen_di SET kenh='app' WHERE chuyen_id='CX90001'",
        '08':"INSERT INTO chuyen_di SELECT * FROM chuyen_di WHERE chuyen_id='CX90001'",
        '09':"UPDATE chuyen_di SET ket_thuc_luc='2026-10-01 07:59' WHERE chuyen_id='CX90001'",
        '10':"UPDATE chuyen_di SET ket_thuc_luc='2026-10-03 08:30' WHERE chuyen_id='CX90001'",
        '11':"UPDATE chuyen_di SET ghi_nhan_luc='2026-10-01 12:30' WHERE chuyen_id='CX90001'",
        '12':"UPDATE thanh_toan SET don_vi='nghin_VND',so_tien=64 WHERE chuyen_id='CX90001'",
        '13':"UPDATE thanh_toan SET so_tien=90000 WHERE chuyen_id='CX90001'",
        '14':"UPDATE chuyen_di SET gia_cuoc_vnd=-64000 WHERE chuyen_id='CX90001'",
        '15':"UPDATE thanh_toan SET thoi_diem='2026-10-03 08:31' WHERE chuyen_id='CX90001'",
        '16':"UPDATE chuyen_di SET ket_thuc_luc=NULL WHERE chuyen_id='CX90001'"}
        for suffix,sql in changes.items():
            with self.subTest(rule=suffix):
                self.db.execute('SAVEPOINT mutation')
                self.db.execute(sql)
                self.assertEqual(self.value('DQ-R'+suffix),1)
                self.db.execute('ROLLBACK TO mutation')
                self.db.execute('RELEASE mutation')
