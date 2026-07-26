import json
import random
import uuid
from datetime import datetime, timedelta

class Simulator:
    def __init__(self, seed: int = 42):
        random.seed(seed)
        self.ground_truth = {
            "identities": {}, # True ID -> [Aliases/Instances]
            "patterns": {}    # Pattern ID -> [FIRs]
        }
    
    def generate_district_firs(self, district_name: str, count: int) -> list:
        firs = []
        for _ in range(count):
            fir = {
                "fir_number": f"FIR/2026/{random.randint(1000, 9999)}",
                "district": district_name,
                "date": (datetime.now() - timedelta(days=random.randint(0, 365))).isoformat(),
                "type": random.choice(["BURGLARY", "THEFT", "ASSAULT"]),
                "suspects": [{"name": f"Suspect_{random.randint(1,100)}", "age": random.randint(18, 50)}],
                "vehicles": [f"KA{random.randint(10,50)}{random.choice(['A','B','C'])}{random.randint(1000,9999)}"]
            }
            firs.append(fir)
        return firs

    def inject_cross_district_serial_pattern(self, firs: list) -> None:
        """Injects a known serial pattern across districts for evaluation."""
        pattern_id = str(uuid.uuid4())
        self.ground_truth["patterns"][pattern_id] = []
        
        target_firs = random.sample(firs, min(3, len(firs)))
        for fir in target_firs:
            fir["type"] = "BURGLARY"
            fir["modus_operandi"] = "Window removal, targeted gold, night time"
            fir["vehicles"] = ["KA01-XYZ-9999"]
            self.ground_truth["patterns"][pattern_id].append(fir["fir_number"])

    def inject_duplicate_identities(self, firs: list) -> None:
        """Injects phonetic/transliteration variations of the same suspect."""
        true_id = str(uuid.uuid4())
        self.ground_truth["identities"][true_id] = []
        
        target_firs = random.sample(firs, min(2, len(firs)))
        aliases = ["Ramesh Kumar", "Ramesh K", "Ramesha", "R. Kumar"]
        for fir in target_firs:
            alias = random.choice(aliases)
            fir["suspects"] = [{"name": alias, "age": 32, "aadhaar_last4": "8912"}]
            self.ground_truth["identities"][true_id].append({"fir": fir["fir_number"], "alias": alias})

    def inject_adversarial_edge_cases(self, firs: list) -> None:
        """Injects adversarial noise to stress-test the Contradiction Engine."""
        # 1. OCR failure on vehicle plate
        firs[0]["vehicles"].append("KA01-XY2-9999") # Similar to KA01-XYZ-9999
        
        # 2. Timeline Contradiction (Same suspect, different districts, same time)
        firs[1]["suspects"] = [{"name": "Adversarial Suspect", "aadhaar_last4": "0000"}]
        firs[1]["date"] = "2026-07-25T02:00:00"
        firs[1]["district"] = "Bengaluru"
        
        firs[2]["suspects"] = [{"name": "Adversarial Suspect", "aadhaar_last4": "0000"}]
        firs[2]["date"] = "2026-07-25T02:05:00"
        firs[2]["district"] = "Mysuru" # Impossible travel time

    def run(self, num_firs=1000):
        print(f"Generating {num_firs} FIRs across Karnataka...")
        firs = []
        for dist in ["Bengaluru", "Mysuru", "Hubballi"]:
            firs.extend(self.generate_district_firs(dist, num_firs // 3))
            
        self.inject_cross_district_serial_pattern(firs)
        self.inject_duplicate_identities(firs)
        self.inject_adversarial_edge_cases(firs)
        
        with open("synthetic_dataset.json", "w") as f:
            json.dump({"firs": firs, "ground_truth": self.ground_truth}, f, indent=2)
            
        print("Generated synthetic_dataset.json with ground truth and adversarial edge cases.")

if __name__ == "__main__":
    sim = Simulator(seed=2026)
    sim.run(num_firs=100)
