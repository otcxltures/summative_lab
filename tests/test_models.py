import tempfile
import os
import sys
import unittest
# ensure project root is on sys.path for imports when running tests directly
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.storage import Storage


class StorageModelTests(unittest.TestCase):
    def setUp(self):
        tf = tempfile.NamedTemporaryFile(delete=False)
        self.db_path = tf.name
        tf.close()
        # initialize path with empty structure
        with open(self.db_path, 'w') as f:
            f.write('{"users": [], "projects": [], "tasks": []}')

    def tearDown(self):
        try:
            os.unlink(self.db_path)
        except Exception:
            pass

    def test_add_user_project_task_flow(self):
        store = Storage(path=self.db_path)
        store.load()
        u = store.add_user({"name": "Alex", "email": "alex@example.com"})
        self.assertIsNotNone(u.get('id'))
        p = store.add_project({"title": "CLI Tool", "description": "desc", "owner_id": u['id']})
        self.assertIsNotNone(p.get('id'))
        t = store.add_task({"title": "Implement add-task", "project_id": p['id'], "assigned_to": u['id']})
        # persist to disk and reload to test persistence
        store.save()
        self.assertIsNotNone(t.get('id'))
        # check relations
        store.load()
        users = store.get_users()
        projects = store.get_projects()
        tasks = store.get_tasks()
        self.assertEqual(len(users), 1)
        self.assertEqual(len(projects), 1)
        self.assertEqual(len(tasks), 1)


if __name__ == '__main__':
    unittest.main()
