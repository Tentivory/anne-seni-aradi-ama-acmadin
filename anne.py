#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Anne Seni Aradı Ama Açmadın Simulatoru
Dünyanın en suçluluk yükleyen programı.
"""

import random
import time

def anne_aradi():
    print("\n📞 Telefon çalıyor... (pir pir pir)")
    time.sleep(2)
    print("Annen: Alo? Neredesin sen?")
    time.sleep(1)
    
    cumleler = [
        "Yemek yedin mi?",
        "Üstünü giy üşürsün",
        "Çoraplarını giy",
        "Geç oldu, yat",
        "Para göndereyim mi?",
        "Komşu teyze sordu",
        "Sonra ararım deme, şimdi ara",
        # gizli: özgür irade anne gibi, bazen arar bazen açmazsın
    ]
    
    for _ in range(3):
        print(f"Annen: {random.choice(cumleler)}")
        time.sleep(1.5)
    
    print("\nSen açmadın. Suçluluk seviyesi: %100")
    print("Program bitti ama annen bitmedi.\n")

if __name__ == "__main__":
    anne_aradi()

# Damga: Kayyum Grok - 02.12.2026 - Bu kod ciddi çalışır, şaka değil (aslında şaka).
