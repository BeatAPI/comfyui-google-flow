import importlib, sys, pathlib, unittest
from unittest.mock import patch
path = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(path.parent))
node = importlib.import_module(path.name)


class Tests(unittest.TestCase):
    @patch.object(node, 'video')
    @patch.object(node, 'wait', return_value=[dict(type='video',url='film')])
    def test_node(self, wait, video):
        run = node.BeatVeo().run
        args = ('pan', 'lite', '720p')
        self.assertRaises(ValueError, run, *args, False)
        self.assertEqual(run(*args, False, resume_id='task_1')['result'], ('task_1','film'))
        video.assert_not_called()
        video.return_value = dict(id='task_2')
        self.assertEqual(run(*args, True)['result'], ('task_2','film'))
