"""
Project: SPECTRA-Q (Cognitive Anti-Jamming Tactical Mesh Network)
Module 3: Tactical Mesh Network (MANET) Dynamic Routing Engine
Lead Developer: Istiak Abir
Research Support, Ideation & Information Gathering: Nusrat Jahan Orin
Department: Information and Communication Engineering (ICE), BAUET
"""

import networkx as nx

class TacticalManetRouter:
    def __init__(self):
        self.graph = nx.Graph()
        # যুদ্ধক্ষেত্রে সৈন্য ও ড্রোন নোডগুলোর সংযোগ এবং লেটেন্সি (ms)
        edges = [
            ("HQ-Command", "Relay-Alpha", 8),
            ("HQ-Command", "UAV-Node-01", 12),
            ("Relay-Alpha", "Squad-Bravo", 10),
            ("UAV-Node-01", "Squad-Bravo", 7),
            ("UAV-Node-01", "Forward-Recon", 9),
            ("Squad-Bravo", "Forward-Recon", 11)
        ]
        for u, v, latency in edges:
            self.graph.add_edge(u, v, weight=latency)

    def find_resilient_route(self, source, target, compromised_node=None):
        """
        কোনো নোড জ্যামড বা ধ্বংস হলে স্বয়ংক্রিয়ভাবে বিকল্প MANET রুট বের করে।
        """
        temp_graph = self.graph.copy()
        if compromised_node and compromised_node in temp_graph:
            temp_graph.remove_node(compromised_node)

        path = nx.shortest_path(temp_graph, source=source, target=target, weight="weight")
        total_latency = nx.shortest_path_length(temp_graph, source=source, target=target, weight="weight")
        return {"route": path, "latency_ms": total_latency}

if __name__ == "__main__":
    router = TacticalManetRouter()
    res = router.find_resilient_route("HQ-Command", "Forward-Recon", compromised_node="UAV-Node-01")
    print("=== SPECTRA-Q: Module 3 (Tactical MANET) ===")
    print(f"Optimal Resilient Route: {' -> '.join(res['route'])} (Latency: {res['latency_ms']} ms)")
