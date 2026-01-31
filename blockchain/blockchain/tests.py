import json
from django.test import TestCase, Client
from django.urls import reverse
from .blockchain_service import BlockchainService


class BlockchainAPITestCase(TestCase):
    def setUp(self):
        self.client = Client()
        # Reset blockchain instance for each test to ensure clean state
        BlockchainService._instance = None

    def test_get_chain(self):
        """Test retrieving the blockchain chain."""
        response = self.client.get(reverse('get_chain'))
        self.assertEqual(response.status_code, 200)

        data = response.json()
        self.assertIn('chain', data)
        self.assertIn('length', data)
        self.assertEqual(data['length'], len(data['chain']))

        # Genesis block should be present
        self.assertGreaterEqual(data['length'], 1)
        genesis = data['chain'][0]
        self.assertEqual(genesis['index'], 1)
        self.assertEqual(genesis['previous_hash'], '0')

    def test_mine_block(self):
        """Test mining a new block."""
        initial_length = len(BlockchainService.get_instance().chain)

        response = self.client.get(reverse('mine_block'))
        self.assertEqual(response.status_code, 200)

        data = response.json()
        self.assertIn('message', data)
        self.assertIn('block', data)
        self.assertEqual(data['message'], 'Block is mined')

        # Check that a new block was added
        blockchain = BlockchainService.get_instance()
        self.assertEqual(len(blockchain.chain), initial_length + 1)

        # Verify the new block
        new_block = data['block']
        self.assertEqual(new_block['index'], initial_length + 1)
        self.assertEqual(new_block['previous_hash'], blockchain.chain[initial_length - 1]['hash'])

    def test_is_chain_valid(self):
        """Test checking if the chain is valid."""
        # Initially, chain should be valid
        response = self.client.get(reverse('is_chain_valid'))
        self.assertEqual(response.status_code, 200)

        data = response.json()
        self.assertIn('message', data)
        self.assertEqual(data['message'], 'blockchain is valid')

    def test_is_chain_invalid_after_tempering(self):
        """Test that chain becomes invalid after tempering."""
        # First, mine a few blocks to have something to temper
        self.client.get(reverse('mine_block'))
        self.client.get(reverse('mine_block'))

        # Temper the blockchain
        response = self.client.get(reverse('temper_blockchain'))
        self.assertEqual(response.status_code, 200)

        # Now check validation
        response = self.client.get(reverse('is_chain_valid'))
        self.assertEqual(response.status_code, 200)

        data = response.json()
        self.assertIn('message', data)
        self.assertEqual(data['message'], 'blockchain is invalid')

    def test_temper_blockchain(self):
        """Test tempering the blockchain."""
        # Mine a block first
        self.client.get(reverse('mine_block'))

        blockchain = BlockchainService.get_instance()
        original_nonce = blockchain.chain[-1]['nonce'] if len(blockchain.chain) > 1 else blockchain.chain[0]['nonce']

        response = self.client.get(reverse('temper_blockchain'))
        self.assertEqual(response.status_code, 200)

        data = response.json()
        # The response should contain the tempered block
        self.assertIn('nonce', data)
        # Nonce should be different after tempering
        self.assertNotEqual(data['nonce'], original_nonce)

    def test_mine_multiple_blocks(self):
        """Test mining multiple blocks and verify chain integrity."""
        for i in range(3):
            response = self.client.get(reverse('mine_block'))
            self.assertEqual(response.status_code, 200)

        blockchain = BlockchainService.get_instance()
        self.assertEqual(len(blockchain.chain), 4)  # genesis + 3 mined

        # Check chain validity
        response = self.client.get(reverse('is_chain_valid'))
        data = response.json()
        self.assertEqual(data['message'], 'blockchain is valid')

    def test_get_chain_after_mining(self):
        """Test getting chain after mining blocks."""
        self.client.get(reverse('mine_block'))
        self.client.get(reverse('mine_block'))

        response = self.client.get(reverse('get_chain'))
        data = response.json()

        self.assertEqual(data['length'], 3)  # genesis + 2
        self.assertEqual(len(data['chain']), 3)

        # Verify indices
        for i, block in enumerate(data['chain']):
            self.assertEqual(block['index'], i + 1)