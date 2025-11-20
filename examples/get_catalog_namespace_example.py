"""Example: Get catalog namespace information by sandbox ID."""

import json

from epicstore_api import EpicGamesStoreAPI


def main() -> None:
    """Print catalog namespace information."""
    # Initialize API
    api = EpicGamesStoreAPI(locale="zh-Hant")
    
    # Example sandbox ID from the URL
    sandbox_id = "48178cccbb65479194ec3bda2ecc8784"
    
    # Option 1: Provide sha256Hash explicitly
    sha256_hash = "a2d8bbd2309340d295d9ca7b3f98097e951bcde75d2aab988a827047c7343cc9"
    
    try:
        print(f"获取 catalog namespace (sandboxId: {sandbox_id})...")
        # Get catalog namespace with explicit hash
        namespace = api.get_catalog_namespace(sandbox_id, sha256_hash=sha256_hash)
        print('Catalog Namespace Response:\n', json.dumps(namespace, indent=4, ensure_ascii=False))
    except Exception as e:
        print(f'Error: {e}')
    
    print("\n" + "="*50 + "\n")
    
    try:
        print("尝试不提供 sha256Hash（需要配置 hash_endpoint）...")
        # Option 2: Try to get hash from hash_endpoint (if configured)
        # This will fail if hash_endpoint is not configured
        namespace2 = api.get_catalog_namespace(sandbox_id)
        print('Catalog Namespace Response (from hash_endpoint):\n', json.dumps(namespace2, indent=4, ensure_ascii=False))
    except Exception as e:
        print(f'Error (expected if hash_endpoint is not configured): {e}')


if __name__ == '__main__':
    main()

