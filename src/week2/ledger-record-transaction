from datetime import datetime, timezone
import hashlib
import json
import uuid
import boto3

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('NonProfitTransactions')
kms = boto3.client('kms', region_name='us-east-1')
s3 = boto3.client('s3', region_name='us-east-1')

KMS_KEY_ID = 'f8dbcc85-14e7-4aa1-a61a-a6cc3e16c891'
BUCKET_NAME = 'nonprofit-ledger-receipts-24110062-2026'


def lambda_handler(event, context):
  try:
    body = (
        json.loads(event['body'])
        if 'body' in event and isinstance(event['body'], str)
        else event
    )

    tx_type = body.get('type', 'INCOME')  # INCOME hoặc EXPENSE
    amount = str(body.get('amount', 0))
    description = body.get('description', '')
    donor_or_recipient = body.get('party', 'Anonymous')

    # 1. Lấy previous_hash từ bản ghi mới nhất
    response = table.scan()
    items = response.get('Items', [])
    if items:
      # Sắp xếp theo thời gian created_at tăng dần để lấy phần tử cuối
      items.sort(key=lambda x: x['created_at'])
      previous_hash = items[-1]['current_hash']
    else:
      previous_hash = '0' * 64  # Genesis hash

    tx_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).isoformat()

    # Dữ liệu dùng để băm (cố định thứ tự bằng sort_keys=True)
    payload_to_hash = {
        'transaction_id': tx_id,
        'created_at': created_at,
        'type': tx_type,
        'amount': amount,
        'description': description,
        'party': donor_or_recipient,
        'previous_hash': previous_hash,
    }
    payload_str = json.dumps(payload_to_hash, sort_keys=True)
    current_hash = hashlib.sha256(payload_str.encode('utf-8')).hexdigest()

    sign_res = kms.sign(
        KeyId=KMS_KEY_ID,
        Message=current_hash.encode('utf-8'),
        MessageType='RAW',
        SigningAlgorithm='RSASSA_PKCS1_V1_5_SHA_256',
    )
    signature_hex = sign_res['Signature'].hex()

    item = {
        **payload_to_hash,
        'current_hash': current_hash,
        'signature': signature_hex,
    }
    table.put_item(Item=item)

    # 5. Lưu bản sao biên lai JSON vào S3
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=f'receipts/{tx_id}.json',
        Body=json.dumps(item, indent=2),
        ContentType='application/json',
    )

    return {
        'statusCode': 201,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
        },
        'body': json.dumps(
            {'message': 'Transaction recorded successfully', 'data': item}
        ),
    }
  except Exception as e:
    return {
        'statusCode': 500,
        'headers': {'Access-Control-Allow-Origin': '*'},
        'body': json.dumps({'error': str(e)}),
    }
