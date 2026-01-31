from django.http import JsonResponse
from django.conf import settings
from .blockchain_service import BlockchainService


def get_chain(request):
    if request.method == "GET":
        blockchain = BlockchainService.get_instance()
        response = {
            'chain': blockchain.chain,
            'length': len(blockchain.chain),
        }
    return JsonResponse(response)


def mine_block(request):

    if request.method == "GET":
        blockchain = BlockchainService.get_instance()
        previous_block = blockchain.get_last_block()
        previous_nonce = previous_block['nonce']
        new_nonce = blockchain.proof_of_work(previous_nonce)
        previous_hash = previous_block['hash']
        block = blockchain.create_block(new_nonce, previous_hash)
        response = {
            'message': 'Block is mined',
            'block': block,
        }

    return JsonResponse(response)


def is_chain_valid(request):

    if request.method == "GET":
        blockchain = BlockchainService.get_instance()
        is_valid = blockchain.is_chain_valid(blockchain.chain)

        if is_valid:
            response = {
                'message': 'blockchain is valid',
            }

        else:
            response = {
                'message': 'blockchain is invalid',
            }

    return JsonResponse(response)


def temper_blockchain(request):

    if request.method == "GET":
        blockchain = BlockchainService.get_instance()

        chain_length = len(blockchain.chain)
        print(chain_length)
        if chain_length > 1:
            blockchain.chain[chain_length - 2]['nonce'] -= settings.BLOCKCHAIN_TEMPER_NONCE_ADJUSTMENT
            tempered_block = blockchain.chain[chain_length - 2]
        else:
            blockchain.chain[chain_length - 1]['nonce'] -= settings.BLOCKCHAIN_TEMPER_NONCE_ADJUSTMENT
            tempered_block = blockchain.chain[chain_length - 1]

    return JsonResponse(tempered_block)
