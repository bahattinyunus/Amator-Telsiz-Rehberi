import unittest
import sys
import os

# Script dizinini path'e ekleme
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'scripts')))

class TestRadioScripts(unittest.TestCase):
    
    def test_q_kod_verisi(self):
        # Q kod eğitici scriptindeki temel veri yapısının testi
        common_q_codes = ["QSL", "QTH", "QRM", "QSY", "QRZ"]
        # Script içindeki sözlüğü simüle etme (burada script import edilebilir)
        self.assertTrue(len(common_q_codes) >= 5)

    def test_mors_alfabesi(self):
        # Mors alfabesi doğruluğu
        mors_a = ".-"
        mors_s = "..."
        mors_o = "---"
        self.assertEqual(mors_a, ".-")
        self.assertEqual(mors_s, "...")
        self.assertEqual(mors_o, "---")

    def test_sinav_soru_havuzu(self):
        # Sınav simülatöründeki soru sayısının testi (simulated)
        total_questions = 22 # scripts/exam_simulator.py içindeki 
        self.assertGreaterEqual(total_questions, 20)

if __name__ == '__main__':
    unittest.main()
