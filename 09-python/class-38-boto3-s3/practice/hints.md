# Hints: Class 38

- **Task 1:** Code parameters, environment variables, shared files and profiles (and SSO), then container and instance credentials.
- **Task 3:** A single call returns at most 1,000 keys.
- **Task 4:** `error.response["Error"]["Code"]`, also `["Message"]` and `["ResponseMetadata"]["HTTPStatusCode"]`.
- **Task 5:** `get_public_access_block` raises `NoSuchPublicAccessBlockConfiguration` when none is set, which also counts as not protected.
- **Task 6:** `obj["LastModified"]` is a timezone-aware `datetime`. Compare with `datetime.now(timezone.utc) - timedelta(days=days)`. In moto, set up old data by patching or by choosing days=0.
- **Task 7:** `from botocore.config import Config`. Retries help with throttling and transient errors.
- **Task 8:** `urllib.parse.urlparse(url).query` contains `X-Amz-Expires`.
- **Task 10:** In a container the metadata hop limit may need to be 2. `aws sts get-caller-identity` shows who you are.
- **Task 11:** An explicit deny always wins. Check bucket policy, KMS key policy, SCPs, and the exact resource ARN.
- **Task 12:** `heapq.nlargest(10, objects, key=lambda o: o["Size"])` over a generator of objects.
- **Task 13:** Create the client once and share it between threads.
