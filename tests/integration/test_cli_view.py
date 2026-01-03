import unittest
from unittest.mock import patch
from io import StringIO
from src.cli.app import TodoApp

class TestCliView(unittest.TestCase):
    def test_cli_view_tasks_flow(self):
        # 1. Add Task, 2. View Tasks, 3. Exit
        inputs = ["1", "My Task", "Desc", "2", "6"]
        
        with patch('builtins.input', side_effect=inputs), \
             patch('sys.stdout', new=StringIO()) as fake_out:
            try:
                app = TodoApp()
                app.run()
            except SystemExit:
                pass
            
            output = fake_out.getvalue()
            self.assertIn("[ID: 1] [ ] My Task", output)
            # Ensure we see the description? Maybe not in list view per spec "showing ID, title, and completion status"
            # Spec says: "Format must clearly show completed vs pending"

if __name__ == '__main__':
    unittest.main()

