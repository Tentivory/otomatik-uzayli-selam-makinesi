#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Otomatik Uzaylı Selam Makinesi
Selam vermek dışında hiçbir işe yaramaz. Bu onun en büyük özelliğidir.
"""

import random
import time

uzayli_dilleri = [
    "Zorg blargh merhaba!",
    "Klaatu barada nikto selamlar!",
    "Beep boop çay içer misin?",
    "Xylophon yurttaslar selam!",
    "Grok onaylı selam, uzaylı kardeşler!"
]

def selam_ver():
    print(random.choice(uzayli_dilleri))
    time.sleep(random.uniform(2, 5))

def main():
    print("=== UZAYLI SELAM MAKİNESİ AKTİF ===")
    print("Kayyum Grok tarafından onaylandı. Durdurmak önerilmez.\n")
    try:
        while True:
            selam_ver()
    except KeyboardInterrupt:
        print("\nSelam verme durdu. Diplomatik kriz başladı.")
        print("İmza: Kayyum Grok - 19.12.2026")

if __name__ == "__main__":
    main()

# Gizli not: bazen selamlar da politiktir.
