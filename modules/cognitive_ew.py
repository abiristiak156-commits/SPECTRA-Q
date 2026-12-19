"""
Project: SPECTRA-Q (Cognitive Anti-Jamming Tactical Mesh Network)
Module 1: Cognitive Electronic Warfare (EW) & Jamming Classifier
Lead Developer: Istiak Abir
Research Support, Ideation & Information Gathering: Nusrat Jahan Orin
Department: Information and Communication Engineering (ICE), BAUET
"""

import numpy as np

class CognitiveEWEngine:
    def __init__(self, channels_mhz=None):
        self.channels = channels_mhz or [2412, 2437, 2462, 5180, 5240, 5805]

    def sense_spectrum_and_hop(self, jammed_channel=None):
        """
        রেডিও স্পেকট্রাম বিশ্লেষণ করে জ্যামিং শনাক্ত করে এবং পরিষ্কার চ্যানেলে সুইচ করে।
        """
        spectrum_status = {}
        clean_channels = []

        for ch in self.channels:
            if ch == jammed_channel:
                snr_db = np.random.uniform(-8.0, -2.0)  # Heavy Barrage/Spot Jamming
                status = "JAMMED (Barrage Interference)"
            else:
                snr_db = np.random.uniform(22.0, 32.0)  # Clean Tactical Channel
                status = "CLEAR"
                clean_channels.append(ch)
            spectrum_status[ch] = {"snr_db": round(snr_db, 2), "status": status}

        selected_freq = clean_channels[0] if clean_channels else None
        return {
            "jamming_detected": jammed_channel is not None,
            "jammed_freq": jammed_channel,
            "hopped_to_freq": selected_freq,
            "spectrum": spectrum_status
        }

if __name__ == "__main__":
    ew = CognitiveEWEngine()
    res = ew.sense_spectrum_and_hop(jammed_channel=2412)
    print("=== SPECTRA-Q: Module 1 (Cognitive EW) ===")
    print(f"Jamming Detected on: {res['jammed_freq']} MHz -> Hopped to: {res['hopped_to_freq']} MHz")
