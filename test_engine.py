import unittest
from engine import compress,decompress,CODEBOOK
class TestEngine(unittest.TestCase):
 def test_roundtrip(self):
  for s in ['', 'Türkçe merhaba', '~~A ~A ~B', 'bugün yapay zekâ hakkında araştırma', 'Merhaba Türkiye!']:
   self.assertEqual(decompress(compress(s)),s)
 def test_all_codes(self):
  for s in CODEBOOK:self.assertEqual(decompress(compress(s)),s)
 def test_no_approximate_counts(self):
  from engine import analyze
  try:import tiktoken
  except ImportError:
   with self.assertRaises(ImportError):analyze('merhaba')
if __name__=='__main__':unittest.main()
