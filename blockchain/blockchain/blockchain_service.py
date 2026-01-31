import datetime
import hashlib
import json
from django.conf import settings


class Blockchain:

    def __init__(self):
        self.chain = []
        self.create_block(nonce=1, previous_hash='0')
        # Add hash to genesis block
        self.chain[0]['hash'] = self.hash(self.chain[0])

    def create_block(self, nonce, previous_hash):
        index = len(self.chain) + 1
        block = {
            'index': index,
            'timestamp': str(datetime.datetime.now()),
            'nonce': nonce,
            'previous_hash': previous_hash,
        }
        self.chain.append(block)
        # Compute and store the block's hash
        block['hash'] = self.hash(block)
        return block

    def get_last_block(self):
        return self.chain[-1]

    def proof_of_work(self, previous_nonce):
        new_nonce = 1
        check_nonce = False

        while not check_nonce:
            hash_operation = hashlib.sha256(str(new_nonce**2 - previous_nonce**2).encode()).hexdigest()
            if hash_operation[:len(settings.BLOCKCHAIN_DIFFICULTY_PREFIX)] == settings.BLOCKCHAIN_DIFFICULTY_PREFIX:
                check_nonce = True

            else:
                new_nonce += 1

        return new_nonce

    def hash(self, block):
        encoded_block = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(encoded_block).hexdigest()

    def is_chain_valid(self, chain):
        previous_block = chain[0]
        block_index = 1

        while block_index < len(chain):
            block = chain[block_index]

            if block['previous_hash'] != previous_block['hash']:
                return False

            previous_nonce = previous_block['nonce']
            current_nonce = block['nonce']
            hash_operation = hashlib.sha256(str(current_nonce**2 - previous_nonce**2).encode()).hexdigest()

            if hash_operation[:len(settings.BLOCKCHAIN_DIFFICULTY_PREFIX)] != settings.BLOCKCHAIN_DIFFICULTY_PREFIX:
                return False

            previous_block = block
            block_index += 1

        return True


class BlockchainService:
    _instance = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = Blockchain()
        return cls._instance