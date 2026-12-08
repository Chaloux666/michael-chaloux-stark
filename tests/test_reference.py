import unittest
from fractions import Fraction
from itertools import product
import random
from lab.reference import ORSet, budget_remaining, candidates, encode, decode, repetition_error, MAX

class TestReference(unittest.TestCase):
    def test_budget(self):
        self.assertEqual(budget_remaining(128,125,3),0)
        for bad in [(4,4,1),(1,-1,0),(True,0,0),(2,1.0,0)]:
            with self.assertRaises(ValueError):
                budget_remaining(*bad)

    def test_add_wins(self):
        a=ORSet().add("x","A:1")
        left,right=a.remove("x"),a.add("x","B:1")
        self.assertEqual(left.merge(right).visible(),frozenset({"x"}))
        self.assertEqual(left.merge(a).visible(),frozenset())
        self.assertEqual(left.merge(right),right.merge(left))

    def test_aci(self):
        a=ORSet().add("x","A:1")
        b=ORSet().add("y","B:1")
        states=[ORSet(),a,b,a.remove("x"),a.merge(b),b.remove("y")]
        for x,y,z in product(states,repeat=3):
            self.assertEqual(x.merge(y),y.merge(x))
            self.assertEqual(x.merge(x),x)
            self.assertEqual(x.merge(y).merge(z),x.merge(y.merge(z)))

    def test_tag_conflict(self):
        with self.assertRaises(ValueError):
            ORSet().add("x","A:1").merge(ORSet().add("y","A:1"))

    def test_codec(self):
        r=random.Random(19)
        for n in (0,1,32,4096):
            ref=r.randbytes(n)
            for data in (ref,b"x"*n,r.randbytes(n)):
                frame=encode(data,ref)
                self.assertEqual(len(frame),min(map(len,candidates(data,ref))))
                self.assertEqual(decode(frame,ref),data)
                self.assertEqual(decode(encode(data)),data)

    def test_codec_corruption_and_limits(self):
        data=b"A"*500
        frame=encode(data)
        bad=bytearray(frame);bad[5]^=1
        with self.assertRaises(ValueError): decode(bytes(bad))
        with self.assertRaises(ValueError): decode(frame+b"junk")
        with self.assertRaises(ValueError): encode(b"x"*(MAX+1))
        r=random.Random(23);ref=r.randbytes(4096);frame=encode(ref,ref)
        self.assertEqual(frame[0],2)
        with self.assertRaises(ValueError): decode(frame,b"Z"*4096)

    def test_repetition(self):
        for n in (1,3,5,7):
            for i in range(11):
                p=Fraction(i,10)
                expected=sum(p**sum(bits)*(1-p)**(n-sum(bits)) for bits in product((0,1),repeat=n) if sum(bits)>n//2)
                self.assertEqual(repetition_error(n,p),expected)
        for i in range(51):
            p=Fraction(i,100)
            self.assertLessEqual(repetition_error(5,p),repetition_error(3,p))
            self.assertLessEqual(repetition_error(3,p),p)
            self.assertGreaterEqual(repetition_error(5,p,Fraction(1,20)),Fraction(1,20))

if __name__=="__main__":
    unittest.main()
