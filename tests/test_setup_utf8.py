import unittest
import check_setup

class SetupUtf8Test(unittest.TestCase):
    def test_isolated_child_can_print_vietnamese_to_pipe(self):
        result = check_setup.chay('-I', '-c', "import sys; sys.stdout.reconfigure(encoding='utf-8' if sys.flags.utf8_mode else 'cp1252'); print('Sẵn sàng')")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), 'Sẵn sàng')
