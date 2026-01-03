import unittest
from unittest.mock import patch
from io import StringIO
from src.cli.app import TodoApp

class TestCliToggle(unittest.TestCase):
    def test_cli_toggle_flow(self):
        # 1. Add, 2. Toggle (ID 1), 3. View, 4. Exit
        inputs = ["1", "Task", "", "5", "1", "2", "6"]
        
        with patch('builtins.input', side_effect=inputs), \
             patch('sys.stdout', new=StringIO()) as fake_out:
            try:
                app = TodoApp()
                app.run()
            except SystemExit:
                pass
            
            output = fake_out.getvalue()
            # Task should be marked completed [x]
            self.assertIn("[ID: 1] [x] Task", output)

if __name__ == '__main__':
    unittest.main()

