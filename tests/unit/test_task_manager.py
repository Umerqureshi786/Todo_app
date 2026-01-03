import unittest
from src.services.task_manager import TaskManager

class TestTaskManager(unittest.TestCase):
    def test_add_task_success(self):
        manager = TaskManager()
        task = manager.add_task("Buy milk", "2% fat")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Buy milk")
        self.assertEqual(task.description, "2% fat")
        self.assertFalse(task.completed)
        self.assertEqual(len(manager._tasks), 1)

    def test_add_task_empty_title(self):
        manager = TaskManager()
        with self.assertRaisesRegex(ValueError, "Title cannot be empty"):
            manager.add_task("", "desc")

    def test_add_task_optional_description(self):
        manager = TaskManager()
        task = manager.add_task("Walk dog")
        self.assertIsNone(task.description)

    def test_get_all_tasks(self):
        manager = TaskManager()
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        tasks = manager.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Task 1")
        self.assertEqual(tasks[1].title, "Task 2")

    def test_update_task(self):
        manager = TaskManager()
        task = manager.add_task("Old Title", "Old Desc")
        updated_task = manager.update_task(task.id, title="New Title", description="New Desc")
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Desc")
        
        # Verify persistence
        stored_task = manager.get_all_tasks()[0]
        self.assertEqual(stored_task.title, "New Title")

    def test_update_task_partial(self):
        manager = TaskManager()
        task = manager.add_task("Title", "Desc")
        # Update only title
        manager.update_task(task.id, title="New Title")
        self.assertEqual(manager.get_all_tasks()[0].title, "New Title")
        self.assertEqual(manager.get_all_tasks()[0].description, "Desc")

    def test_update_task_not_found(self):
        manager = TaskManager()
        with self.assertRaisesRegex(ValueError, "not found"):
            manager.update_task(999, "Title")

    def test_toggle_complete(self):
        manager = TaskManager()
        task = manager.add_task("Task")
        self.assertFalse(task.completed)
        
        updated = manager.toggle_complete(task.id)
        self.assertTrue(updated.completed)
        self.assertTrue(task.completed) # Should modify in place or return modified
        
        updated = manager.toggle_complete(task.id)
        self.assertFalse(updated.completed)

    def test_delete_task(self):
        manager = TaskManager()
        task = manager.add_task("Task to delete")
        self.assertTrue(manager.delete_task(task.id))
        self.assertEqual(len(manager.get_all_tasks()), 0)
        
    def test_delete_task_not_found(self):
        manager = TaskManager()
        with self.assertRaisesRegex(ValueError, "not found"):
            manager.delete_task(999)

if __name__ == '__main__':
    unittest.main()