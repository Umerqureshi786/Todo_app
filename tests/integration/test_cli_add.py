import unittest
from unittest.mock import patch
from io import StringIO
import sys
from src.cli.app import TodoApp

class TestCliAdd(unittest.TestCase):
    def test_cli_add_task_flow(self):
        # Simulate inputs: "1" (Add), "Buy Milk" (Title), "" (Desc), "6" (Exit)
        inputs = ["1", "Buy Milk", "", "6"]
        
        with patch('builtins.input', side_effect=inputs), \
             patch('sys.stdout', new=StringIO()) as fake_out:
            try:
                app = TodoApp()
                app.run()
            except SystemExit:
                pass
            
            output = fake_out.getvalue()
            self.assertIn("Task created successfully! ID: 1", output)

if __name__ == '__main__':
    unittest.main()