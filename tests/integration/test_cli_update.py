import unittest
from unittest.mock import patch
from io import StringIO
from src.cli.app import TodoApp

class TestCliUpdate(unittest.TestCase):
    def test_cli_update_task_flow(self):
        # 1. Add, 2. Update (ID 1), 3. View, 4. Exit
        inputs = ["1", "Old", "Desc", "3", "1", "New", "NewDesc", "2", "6"]
        
        with patch('builtins.input', side_effect=inputs), \
             patch('sys.stdout', new=StringIO()) as fake_out:
            try:
                app = TodoApp()
                app.run()
            except SystemExit:
                pass
            
            output = fake_out.getvalue()
            self.assertIn("[ID: 1] [ ] New", output)

if __name__ == '__main__':
    unittest.main()

