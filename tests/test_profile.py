import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT=Path('capstone/skills/caseco-dq-profile/scripts/profile.py').resolve()
class ProfileTest(unittest.TestCase):
    def profile(self, driver='TX1234', fare=64000):
        with tempfile.TemporaryDirectory() as folder:
            trips=Path(folder)/'trips.csv';payments=Path(folder)/'payments.csv'
            with trips.open('w',newline='',encoding='utf-8') as f:
                w=csv.writer(f);w.writerow(['chuyen_id','tai_xe_id','kenh','trang_thai','dat_luc','ket_thuc_luc','gia_cuoc_vnd','ghi_nhan_luc']);w.writerow(['C900',driver,'ung_dung','hoan_thanh','2026-10-01 08:00','2026-10-01 08:30',fare,'2026-10-01 08:31'])
            with payments.open('w',newline='',encoding='utf-8') as f:
                w=csv.writer(f);w.writerow(['thanh_toan_id','chuyen_id','so_tien','don_vi','trang_thai','thoi_diem']);w.writerows([['T1','C900',32000,'VND','thanh_cong','2026-10-01 08:31'],['T2','C900',32000,'VND','thanh_cong','2026-10-01 08:32'],['T3','C900',90000,'VND','that_bai','2026-10-01 08:33']])
            original=trips.read_bytes(),payments.read_bytes()
            r=subprocess.run([sys.executable,'-X','utf8',str(SCRIPT),str(trips),'--thanh-toan',str(payments),'--ngay-trich','2026-10-02 06:00'],capture_output=True,text=True,encoding='utf-8')
            self.assertEqual(r.returncode,0,r.stderr)
            self.assertEqual(original,(trips.read_bytes(),payments.read_bytes()))
            return r.stdout

    def test_split_successful_payments_and_failed_attempt_do_not_raise_mismatch(self):
        self.assertNotIn('lệch giá cước',self.profile())

    def test_bad_driver_format_does_not_assert_duplicate_identity(self):
        output=self.profile('TX1234-B')
        self.assertIn('| Hợp lệ | LOI | tai_xe_id |',output)
        self.assertNotIn('đăng ký hai lần',output)

    def test_payment_row_count_includes_failed_attempts(self):
        self.assertIn("Số dòng thanh toán: 3", self.profile())

    def test_headline_counts_definite_errors_separately_from_suspicions(self):
        self.assertIn("Tổng: 2 lỗi chắc chắn; 1 nghi vấn; 3 phát hiện", self.profile("TX1234-B", fare=47))
