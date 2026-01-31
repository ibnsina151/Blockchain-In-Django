# Blockchain In Django

This is a simple blockchain implementation built with Django, created for educational purposes. It demonstrates core blockchain concepts like proof-of-work, hashing, and chain validation. The code is structured with separation of concerns: business logic in services, HTTP handling in views, and configuration in Django settings.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation

1. **Clone the repository** (or ensure you have the project files):
   ```bash
   git clone <repository-url>
   cd blockchain
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   This installs Django 6.0.1 and any other required packages.

3. **Run database migrations** (though this project uses an in-memory blockchain, Django still requires basic setup):
   ```bash
   python manage.py migrate
   ```

## Running Locally

1. **Start the Django development server**:
   ```bash
   python manage.py runserver
   ```

2. **Access the application**:
   - The server will run on `http://127.0.0.1:8000/` by default.
   - Use tools like `curl`, Postman, or a web browser to interact with the API endpoints.

## API Endpoints

The application provides the following GET endpoints:

- **GET /get_chain/**: Retrieves the full blockchain as JSON, including all blocks and the chain length.
- **GET /mine_block/**: Mines a new block using proof-of-work and adds it to the chain. Returns the mined block details.
- **GET /is_chain_valid/**: Checks if the blockchain is valid (no tampering detected). Returns a message indicating validity.
- **GET /temper_blockchain/**: Demonstrates tampering by modifying a block's nonce. Returns the modified block (for educational purposes only).

Example usage with `curl`:
```bash
# Get the blockchain
curl http://127.0.0.1:8000/get_chain/

# Mine a new block
curl http://127.0.0.1:8000/mine_block/

# Check validity
curl http://127.0.0.1:8000/is_chain_valid/
```

## Project Structure

- `blockchain_service.py`: Contains the `Blockchain` class (with methods for block creation, hashing, proof-of-work, and validation) and a `BlockchainService` singleton manager to avoid global state.
- `views.py`: Django views that handle HTTP requests/responses and use dependency injection to access the blockchain instance.
- `settings.py`: Django configuration, including blockchain-specific settings like difficulty prefix and temper adjustment values.

## Blockchain Class Methods

| Method | Description |
| --- | --- |
| `__init__` | Initializes the blockchain with a genesis block. |
| `create_block` | Creates and appends a new block to the chain. |
| `get_last_block` | Returns the most recent block in the chain. |
| `proof_of_work` | Performs proof-of-work to find a valid nonce. |
| `hash` | Computes the SHA-256 hash of a block. |
| `is_chain_valid` | Validates the entire blockchain for integrity. |

## Views Functions

| Function | Description |
| --- | --- |
| `get_chain` | Returns the full blockchain data. |
| `mine_block` | Mines and adds a new block to the chain. |
| `is_chain_valid` | Checks and reports blockchain validity. |
| `temper_blockchain` | Simulates tampering for demonstration. |

## Configuration

Blockchain behavior can be customized in `settings.py`:
- `BLOCKCHAIN_DIFFICULTY_PREFIX`: String prefix for proof-of-work difficulty (e.g., '0000').
- `BLOCKCHAIN_TEMPER_NONCE_ADJUSTMENT`: Value to subtract from nonce in tampering demo.

## Notes

- This is a simplified, educational implementation. Real blockchains include features like networking, consensus algorithms, and transaction handling.
- The blockchain state is in-memory and resets on server restart.
- For production use, additional security, performance optimizations, and testing would be required.