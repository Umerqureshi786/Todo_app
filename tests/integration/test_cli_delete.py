import unittest
from unittest.mock import patch
from io import StringIO
from src.cli.app import TodoApp

class TestCliDelete(unittest.TestCase):
    def test_cli_delete_flow(self):
        # 1. Add, 2. Delete (ID 1), 3. View, 4. Exit
        inputs = ["1", "To Delete", "", "4", "1", "2", "6"]
        
        with patch('builtins.input', side_effect=inputs), \
             patch('sys.stdout', new=StringIO()) as fake_out:
            try:
                app = TodoApp()
                app.run()
            except SystemExit:
                pass
            
            output = fake_out.getvalue()
            self.assertIn("Task deleted successfully.", output)
            self.assertIn("No tasks found.", output)

if __name__ == '__main__':
    unittest.main()

