import json, hashlib, base64, boto3
from datetime import datetime, timezone

dynamodb = boto3.resource("dynamodb", region_name="us-east-1")
kms = boto3.client("kms", region_name="us-east-1")
s3 = boto3.client("s3", region_name="us-east-1")

TABLE_NAME = "NonProfitTransactions"
BUCKET_NAME = "nonprofit-ledger-receipts-24110062-2026"
KMS_KEY_ID = "f8dbcc85-14e7-4aa1-a61a-a6cc3e16c891"

def lambda_handler(event, context):
    table = dynamodb.Table(TABLE_NAME)
    resp = table.scan()
    items = sorted(resp.get("Items", []), key=lambda x: x["created_at"])

    total_records = len(items)
    latest_hash = items[-1]["current_hash"] if items else "0" * 64
    timestamp = datetime.now(timezone.utc).isoformat()

    payload = {
        "snapshot_time": timestamp,
        "total_records": total_records,
        "latest_hash": latest_hash,
    }
    canonical = json.dumps(payload, sort_keys=True).encode("utf-8")
    snapshot_hash = hashlib.sha256(canonical).hexdigest()

    sign_resp = kms.sign(
        KeyId=KMS_KEY_ID,
        Message=canonical,
        MessageType="RAW",
        SigningAlgorithm="RSASSA_PKCS1_V1_5_SHA_256",
    )
    payload["snapshot_hash"] = snapshot_hash
    payload["signature"] = sign_resp["Signature"].hex()

    key = f"snapshots/snapshot_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}.json"
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=key,
        Body=json.dumps(payload, indent=2).encode("utf-8"),
        ContentType="application/json",
    )

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Snapshot saved", "s3_key": key, "snapshot": payload}),
    }
