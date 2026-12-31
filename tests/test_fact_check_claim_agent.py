import unittest
from fact_check_claim_agent import *
class T(unittest.TestCase):
 def test_supported(self):
  self.assertEqual(check_claim("BME280 measures humidity over I2C",EVIDENCE)["verdict"],"supported")
 def test_number_contradiction(self):
  self.assertEqual(check_claim("ESP32 deep sleep current is about 500 microamps",EVIDENCE)["verdict"],"contradicted")
 def test_insufficient(self):
  self.assertEqual(check_claim("Penguins fly south in winter",EVIDENCE)["verdict"],"insufficient_evidence")
 def test_negation(self):
  r=check_claim("BME280 does not measure humidity over I2C",EVIDENCE)
  self.assertTrue(r["negation_flip"]); self.assertEqual(r["verdict"],"contradicted")
 def test_empty(self): self.assertRaises(ValueError,check_claim,"",EVIDENCE)
 def test_numbers(self): self.assertEqual(numbers("a 10 and 3.5"),{"10","3.5"})
 def test_overlap_range(self):
  r=check_claim("LoRa 865 MHz India",EVIDENCE); self.assertTrue(0<=r["overlap"]<=1)
if __name__=="__main__": unittest.main()
