# tests/test_secure_msg.py
import subprocess
import json
import os

def run_command(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result

def test_pipeline():
    print("--- Test 1: Key Generation ---")
    res = run_command("python3 main.py --action keygen")
    print(res.stdout)
    assert os.path.exists("private.pem")
    assert os.path.exists("public.pem")
    print("OK")

    print("\n--- Test 2: Full Pipeline (Send & Receive) ---")
    msg = "Test Message 123"
    res = run_command(f'python3 main.py --action send --msg "{msg}"')
    packet = json.loads(res.stdout)
    with open("msg.json", "w") as f:
        json.dump(packet, f)
    
    res = run_command("python3 main.py --action receive --packet msg.json")
    print(res.stdout.strip())
    assert msg in res.stdout
    print("OK")

    print("\n--- Test 3: Attack 1 (Corruption of Ciphertext) ---")
    packet['ciphertext'] = "AAAA" + packet['ciphertext'][4:]
    with open("corrupted_msg.json", "w") as f:
        json.dump(packet, f)
    res = run_command("python3 main.py --action receive --packet corrupted_msg.json")
    print(f"Result (should show error): {res.stdout.strip()}")
    assert "InvalidTag" in res.stdout or "Erreur" in res.stdout
    print("OK")

    print("\n--- Test 4: Attack 2 (Falsification of Signature) ---")
    # Reload valid packet
    res = run_command(f'python3 main.py --action send --msg "{msg}"')
    packet = json.loads(res.stdout)
    packet['signature'] = "AAAA" + packet['signature'][4:]
    with open("fake_sig.json", "w") as f:
        json.dump(packet, f)
    res = run_command("python3 main.py --action receive --packet fake_sig.json")
    print(f"Result (should show signature error): {res.stdout.strip()}")
    assert "Signature invalide" in res.stdout
    print("OK")

if __name__ == "__main__":
    if not os.path.exists("secure_msg"):
        os.chdir("/home/arovana/Bureau/L2/secure_msg")
    else:
        os.chdir("secure_msg")
    test_pipeline()
