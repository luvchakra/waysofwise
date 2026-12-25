"""The aws CLI pointed at our R2 account (needs R2_ACCOUNT_ID and the AWS_* keys). Shared by the R2 tools."""
import os, subprocess


def aws(*args, check=True):
    return subprocess.run(['aws', '--endpoint-url', f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com", '--region', 'auto', *args], check=check, capture_output=True, text=True)
