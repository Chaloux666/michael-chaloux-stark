import unittest
from fractions import Fraction
from lab.publication_references import campaign, schur_certificate, contract_step, contract_restore, compose

class PublicationReferences(unittest.TestCase):
    def test_finite_campaign(self):
        self.assertEqual(campaign()["checks"], {"F02":810,"F11":2001,"F15":2667})
    def test_invalid_witness(self):
        self.assertFalse(schur_certificate(3,2,2,Fraction(2)))
        for d in (0,-1,True):
            with self.assertRaises(ValueError): schur_certificate(3,2,d,Fraction(1))
        with self.assertRaises(ValueError): schur_certificate(3,2,2,1)
    def test_residual(self):
        self.assertEqual(contract_step(-3),(-2,1))
        self.assertNotEqual(contract_step(2)[1],contract_step(3)[1])
        for q,r in ((0,2),(0,True),(500000,1)):
            with self.assertRaises(ValueError): contract_restore(q,r)
    def test_composition_refusals(self):
        for value,steps,budget in ((0,("missing",),1),(0,("double",),0),(1000000,("increment",),1),(True,(),1),(0,(),33)):
            with self.assertRaises(ValueError): compose(value,steps,budget)
