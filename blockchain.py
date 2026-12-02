import hashlib
import time

class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        # On combine toutes les données du bloc en une seule chaîne
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}"
        # On utilise SHA-256 pour créer une empreinte unique
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        # Le premier bloc de la chaîne (le bloc "Genesis")
        return Block(0, time.time(), "Bloc Genesis", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, new_data):
        latest_block = self.get_latest_block()
        new_index = latest_block.index + 1
        new_timestamp = time.time()
        new_previous_hash = latest_block.hash
        
        new_block = Block(new_index, new_timestamp, new_data, new_previous_hash)
        self.chain.append(new_block)

    def is_chain_valid(self):
        # Vérifie l'intégrité de toute la chaîne
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]

            # 1. Vérifier si le hash du bloc actuel est correct
            if current_block.hash != current_block.calculate_hash():
                print(f"❌ Erreur : Le bloc {current_block.index} a été modifié (Hash invalide).")
                return False

            # 2. Vérifier si le lien avec le bloc précédent est intact
            if current_block.previous_hash != previous_block.hash:
                print(f"❌ Erreur : Le lien entre le bloc {i-1} et le bloc {i} est brisé.")
                return False

        return True

# --- ZONE DE TEST ---
if __name__ == "__main__":
    print("--- Création de la Blockchain ---")
    ma_blockchain = Blockchain()
    
    # Ajout de quelques blocs
    ma_blockchain.add_block("Alice envoie 10 BTC à Bob")
    ma_blockchain.add_block("Bob envoie 5 BTC à Charlie")
    ma_blockchain.add_block("Charlie envoie 2 BTC à Alice")

    # Affichage de la chaîne
    for block in ma_blockchain.chain:
        print(f"\nBloc #{block.index}")
        print(f"Données : {block.data}")
        print(f"Hash : {block.hash[:20]}...") # On coupe pour l'affichage
        print(f"Hash Précédent : {block.previous_hash[:20]}...")

    print("\n--- Vérification de l'intégrité ---")
    print(f"La blockchain est-elle valide ? : {ma_blockchain.is_chain_valid()}")

    # --- SIMULATION DE TRICHE ---
    print("\n--- Tentative de modification frauduleuse ---")
    print("On modifie les données du Bloc 1...")
    ma_blockchain.chain[1].data = "Alice envoie 1000 BTC à Bob (TRICHE)"
    
    print(f"La blockchain est-elle toujours valide ? : {ma_blockchain.is_chain_valid()}")
