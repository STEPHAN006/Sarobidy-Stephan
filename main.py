# main.py
import argparse, json
from keygen import generate_rsa_keys
from encrypt import encrypt_message
from decrypt import decrypt_message
from sign import sign_message
from load_keys import load_private, load_public

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--action', choices=['keygen','send','receive'], required=True)
    p.add_argument('--msg', help='Message à envoyer')
    p.add_argument('--packet', help='Fichier JSON reçu')
    args = p.parse_args()
    
    if args.action == 'keygen':
        generate_rsa_keys()
    elif args.action == 'send':
        try:
            priv = load_private('private.pem')
            pub = load_public('public.pem')
            pkt = encrypt_message(args.msg, pub)
            
            raw = json.dumps(
                {k: pkt[k] for k in ["enc_aes_key","nonce","ciphertext"]}
            ).encode()
            pkt['signature'] = sign_message(raw, priv)
            print(json.dumps(pkt, indent=2))
        except FileNotFoundError:
            print("Erreur : Clés RSA introuvables. Lancez d'abord --action keygen.")
    elif args.action == 'receive':
        try:
            priv = load_private('private.pem')
            pub = load_public('public.pem')
            with open(args.packet) as f: 
                pkt = json.load(f)
            print('Message reçu :', decrypt_message(pkt, priv, pub))
        except FileNotFoundError:
            print(f"Erreur : Clés RSA ou fichier paquet '{args.packet}' introuvable.")
        except Exception as e:
            print(f"Erreur lors de la réception : {e}")

if __name__ == '__main__':
    main()
