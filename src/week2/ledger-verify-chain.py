import hashlib
import json
import boto3
dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('NonProfitTransactions')
kms = boto3.client('kms', region_name='us-east-1')
KMS_KEY_ID = 'f8dbcc85-14e7-4aa1-a61a-a6cc3e16c891'
def lambda_handler(event, context):
    try:
        response = table.scan()
        items = response.get('Items', [])
        if not items:
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*',
                },
                'body': json.dumps({
                    'valid': True,
                    'message': 'Ledger is empty',
                    'total_records': 0,
                }),
            }
        items.sort(key=lambda x: x['created_at'])
        expected_prev_hash = '0' * 64
        for idx, item in enumerate(items):
            tx_id = item['transaction_id']
            if item['previous_hash'] != expected_prev_hash:
                return {
                    'statusCode': 200,
                    'headers': {'Access-Control-Allow-Origin': '*'},
                    'body': json.dumps({
                        'valid': False,
                        'reason': 'Broken hash chain (previous_hash mismatch)',
                        'corrupted_transaction_id': tx_id,
                        'index': idx,
                    }),
                }
            payload_to_hash = {
                'transaction_id': item['transaction_id'],
                'created_at': item['created_at'],
                'type': item['type'],
                'amount': str(item['amount']),
                'description': item['description'],
                'party': item['party'],
                'previous_hash': item['previous_hash'],
            }
            recalculated_hash = hashlib.sha256(
                json.dumps(payload_to_hash, sort_keys=True).encode('utf-8')
            ).hexdigest()
            if recalculated_hash != item['current_hash']:
                return {
                    'statusCode': 200,
                    'headers': {'Access-Control-Allow-Origin': '*'},
                    'body': json.dumps({
                        'valid': False,
                        'reason': 'Data tampered (SHA-256 hash mismatch)',
                        'corrupted_transaction_id': tx_id,
                        'index': idx,
                    }),
                }
            try:
                verify_res = kms.verify(
                    KeyId=KMS_KEY_ID,
                    Message=item['current_hash'].encode('utf-8'),
                    MessageType='RAW',
                    Signature=bytes.fromhex(item['signature']),
                    SigningAlgorithm='RSASSA_PKCS1_V1_5_SHA_256',
                )
                if not verify_res.get('SignatureValid'):
                    raise ValueError('SignatureInvalid')
            except Exception:
                return {
                    'statusCode': 200,
                    'headers': {'Access-Control-Allow-Origin': '*'},
                    'body': json.dumps({
                        'valid': False,
                        'reason': 'Invalid KMS digital signature',
                        'corrupted_transaction_id': tx_id,
                        'index': idx,
                    }),
                }
            expected_prev_hash = item['current_hash']
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*',
            },
            'body': json.dumps({
                'valid': True,
                'message': 'Ledger integrity verified successfully',
                'total_records': len(items),
            }),
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'error': str(e)}),
        }
