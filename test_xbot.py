import unittest
from Xbot import demo_search, validate_search, draft_reply, DEMO_POSTS

class TestPreview(unittest.TestCase):
    def test_demo_search(self):
        self.assertEqual(len(demo_search("python", 2)), 2)
        self.assertEqual(demo_search("not present", 5), [])
    def test_inputs(self):
        for q,c in [("", 1), ("x", "bad"), ("x", 0), ("x", 26)]:
            with self.subTest(q=q,c=c), self.assertRaises(ValueError):
                validate_search(q,c)
    def test_draft(self):
        self.assertEqual(draft_reply(DEMO_POSTS[0], "Thanks!"), "@demo-user Thanks!")
        with self.assertRaises(ValueError): draft_reply(DEMO_POSTS[0], " ")

if __name__ == "__main__": unittest.main()
