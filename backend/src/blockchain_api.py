import hashlib
import json
from datetime import datetime

class Blockchain:
    def __init__(self):
        self.chain = []
        self.create_genesis_block()

    def create_genesis_block(self):
        # Genesis block has no previous hash, so we pass '0'
        self.add_block(
            citizen_id="GENESIS",
            data={
                "type": "Genesis Block",
                "fields": {"message": "Initial block of the Citizen Data Vault Blockchain"}
            },
            action="initialize",
            authorized_by="System",
            previous_hash="0"
        )

    def add_block(self, citizen_id, data, action, authorized_by, previous_hash=None):
        if previous_hash is None and len(self.chain) > 0:
            previous_hash = self.get_latest_block()["current_hash"]
        elif len(self.chain) == 0:
            previous_hash = "0" # Ensure genesis block has a '0' previous_hash

        block_data = {
            "index": len(self.chain),
            "timestamp": datetime.now().isoformat(),
            "citizen_id": citizen_id,
            "data": data,
            "action": action,
            "authorized_by": authorized_by,
            "previous_hash": previous_hash,
        }
        # Calculate hash before adding it to the block
        current_hash = self.calculate_hash(block_data)
        block_data["current_hash"] = current_hash
        self.chain.append(block_data)
        return block_data

    def calculate_hash(self, block_data):
        # Ensure the dictionary is ordered for consistent hashing.
        # Exclude 'current_hash' if it exists, as it's being calculated.
        temp_block = block_data.copy()
        if "current_hash" in temp_block:
            del temp_block["current_hash"]
        block_string = json.dumps(temp_block, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    def get_latest_block(self):
        return self.chain[-1]

    def is_valid_chain(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]

            # Re-calculate the hash of the current block's data (excluding its own current_hash)
            # and compare it with the stored current_hash
            if current_block["current_hash"] != self.calculate_hash(current_block):
                return False

            # Check if the previous_hash in the current block matches the actual hash of the previous block
            if current_block["previous_hash"] != previous_block["current_hash"]:
                return False
        return True

    def export_chain_to_json(self, filename="citizen_blockchain.json"):
        with open(filename, "w") as f:
            json.dump(self.chain, f, indent=4)
        print(f"Blockchain exported to {filename}")

    def get_chain(self):
        return self.chain

# Global blockchain instance
blockchain = Blockchain()

# Initialize with example data
citizen_id = "EG-12345678901234"

# Block 1: National ID Registration
blockchain.add_block(
    citizen_id=citizen_id,
    data={
        "type": "National ID",
        "fields": {
            "full_name": "Ahmed Mohamed",
            "date_of_birth": "1995-05-20",
            "place_of_birth": "Giza, Egypt",
            "gender": "Male",
            "address": "456 Nile St, Giza, Egypt"
        }
    },
    action="register",
    authorized_by="Ministry of Interior"
)

# Block 2: Vaccination Record
blockchain.add_block(
    citizen_id=citizen_id,
    data={
        "type": "Vaccination Record",
        "fields": {
            "vaccine_name": "Influenza Vaccine",
            "dose_number": 1,
            "date_administered": "2024-01-15",
            "administered_by": "Giza Public Hospital"
        }
    },
    action="add",
    authorized_by="Ministry of Health"
)

# Block 3: University Certificate
blockchain.add_block(
    citizen_id=citizen_id,
    data={
        "type": "University Certificate",
        "fields": {
            "university_name": "Ain Shams University",
            "degree": "Bachelor of Arts in Economics",
            "graduation_date": "2017-07-01",
            "major": "Economics"
        }
    },
    action="add",
    authorized_by="Ain Shams University"
)

# Block 4: Access Request
blockchain.add_block(
    citizen_id=citizen_id,
    data={
        "type": "Access Request",
        "fields": {
            "requested_data_type": "Vaccination Record",
            "purpose": "Travel visa application",
            "request_date": "2025-02-10"
        }
    },
    action="access",
    authorized_by="Ministry of Foreign Affairs"
)

