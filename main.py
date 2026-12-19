"""
Project: SPECTRA-Q | Contributors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.cognitive_ew import CognitiveEWEngine
from modules.tactical_manet import TacticalManetRouter
from modules.pqc_messenger import PostQuantumMessenger

def run_spectra_q():
    pqc = PostQuantumMessenger().encrypt_and_embed("SECTOR-7 CLEAR")
    ew = CognitiveEWEngine().sense_spectrum_and_hop(jammed_channel=2412)
    net = TacticalManetRouter().find_resilient_route("HQ-Command", "Forward-Recon", "UAV-Node-01")
    print(f"PQC: {pqc['algorithm']} | Freq Hop: {ew['hopped_to_freq']} MHz | Route: {'->'.join(net['route'])}")

if __name__ == "__main__":
    run_spectra_q()
