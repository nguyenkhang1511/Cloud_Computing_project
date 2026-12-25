from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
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

CORS_HEADERS = {
    'Content-Type': 'application/json',
    'Access-Control-Allow-Origin': '*',
}


def bad_request(message):
    return {
        'statusCode': 400,
        'headers': CORS_HEADERS,
        'body': json.dumps({'error': message}),
    }


def lambda_handler(event, context):
    try:
        # Hỗ trợ cả gọi từ API Gateway (body là JSON string) và test trực tiếp trên Lambda Console
        if not isinstance(event, dict):
            return bad_request('Invalid request event')

        if 'body' in event:
            raw_body = event['body']
            if raw_body is None:
                return bad_request('Request body is required')
            try:
                body = json.loads(raw_body) if isinstance(raw_body, str) else raw_body
            except json.JSONDecodeError:
                return bad_request('Invalid JSON body')
        else:
            body = event

        if not isinstance(body, dict):
            return bad_request('Request body must be a JSON object')

        # Kiểm tra các trường bắt buộc
        required_fields = ['type', 'amount', 'description', 'party']
        missing = [
            f for f in required_fields
            if f not in body or body[f] is None or (isinstance(body[f], str) and body[f].strip() == '')
        ]
        if missing:
            return bad_request(f"Missing required fields: {', '.join(missing)}")

        # Kiểm tra loại giao dịch
        if not isinstance(body['type'], str):
            return bad_request("Invalid 'type': must be INCOME or EXPENSE")
        tx_type = body['type'].strip().upper()
        if tx_type not in ('INCOME', 'EXPENSE'):
            return bad_request("Invalid 'type': must be INCOME or EXPENSE")

        # Kiểm tra số tiền (phải là số dương hữu hạn, giữ dạng chuỗi để khớp hash Tuần 2)
        raw_amount = body['amount']
        if isinstance(raw_amount, bool) or not isinstance(raw_amount, (int, float, str)):
            return bad_request("Invalid 'amount': must be a numeric value")
        amount = str(raw_amount).strip()
        try:
            amount_val = Decimal(amount)
            if not amount_val.is_finite() or amount_val <= 0:
                return bad_request("Invalid 'amount': must be a positive number")
        except InvalidOperation:
            return bad_request("Invalid 'amount': must be a numeric value")

        # Kiểm tra chuỗi mô tả và đối tác
        if not isinstance(body['description'], str) or not isinstance(body['party'], str):
            return bad_request("Invalid 'description' or 'party': must be strings")
        description = body['description'].strip()
        donor_or_recipient = body['party'].strip()

        # 1. Lấy previous_hash từ bản ghi mới nhất
        response = table.scan()
        items = response.get('Items', [])
        if items:
            # Sắp xếp theo thời gian created_at tăng dần để lấy phần tử cuối
            items.sort(key=lambda x: x['created_at'])
            previous_hash = items[-1]['current_hash']
        else:
            previous_hash = '0' * 64  # Genesis hash

        # 2. Tạo thông tin giao dịch mới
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

        # 3. Ký số bằng AWS KMS (RSA_2048)
        sign_res = kms.sign(
            KeyId=KMS_KEY_ID,
            Message=current_hash.encode('utf-8'),
            MessageType='RAW',
            SigningAlgorithm='RSASSA_PKCS1_V1_5_SHA_256',
        )
        signature_hex = sign_res['Signature'].hex()

        # 4. Lưu vào DynamoDB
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
            'headers': CORS_HEADERS,
            'body': json.dumps(
                {'message': 'Transaction recorded successfully', 'data': item}
            ),
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': CORS_HEADERS,
            'body': json.dumps({'error': str(e)}),
        }
