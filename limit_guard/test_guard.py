import unittest
from .guard import Bounds, run_search, ZERO


class LimitTests(unittest.TestCase):
    def setUp(self):
        self.box=Bounds((-2,-3,-1),(2,3,1))

    def test_drop_in(self):
        seen=[]
        def action(p,d):seen.append((p,d));return d
        self.assertIsNone(self.box.wrap(action,outside='skip')(ZERO,(3,0,0)))
        self.assertEqual(seen,[])
        with self.assertRaises(ValueError):self.box.wrap(action)(ZERO,(3,0,0))
        self.assertEqual(self.box.wrap(action,outside='clip')((1,2,-1),(2,2,-2)),(1,1,0))
        self.assertEqual(self.box.wrap(action)(ZERO,(-1,1,1)),(-1,1,1))
        with self.assertRaises(ValueError):self.box.step((9,0,0),ZERO)
        with self.assertRaises(TypeError):self.box.step(ZERO,(.9,0,0))

    def test_skip_missing_pair(self):
        def forbidden(*args):raise AssertionError('No legal pair')
        a=run_search(lambda p:p,lambda p:-sum(map(abs,p)),Bounds(ZERO,(2,2,2)),correction=forbidden)
        self.assertEqual(a.position,ZERO)

    def test_no_interior_regression(self):
        for steps in [(1,),(2,1),(3,1)]:
            for delta in [None, lambda a,b:(0,1,0), lambda a,b:ZERO]:
                def trajectory(bounds):
                    return run_search(lambda p:p,lambda p:-sum((v-x)**2 for v,x in zip(p,(1,-1,2))),
                                      bounds,correction=delta,steps=steps)
                self.assertEqual(trajectory(None),trajectory(Bounds((-9,)*3,(9,)*3)))

    def test_clipping_and_budget(self):
        for cap in range(1,26):
            calls=[]
            def request(p):
                self.assertTrue(self.box.contains(p))
                calls.append(p)
                return p
            r=run_search(request,lambda p:sum(p),self.box,correction=lambda a,b:(3,3,3),cap=cap)
            self.assertLessEqual(r.requests,cap)
            self.assertEqual(tuple(calls),r.path)
            self.assertEqual(calls[-1],r.position)
            if cap>=4:self.assertIn('clipped landing',r.operations)
