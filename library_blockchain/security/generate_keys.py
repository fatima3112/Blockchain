
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization
from pathlib import Path

# Créer une paire de clés ECDSA
private_key = ec.generate_private_key(
    ec.SECP256R1()
)

public_key = private_key.public_key()

# Dossier de stockage
Path("security/keys").mkdir(
    parents=True,
    exist_ok=True
)

# Sauvegarder la clé privée
with open("security/keys/librarian_private.pem", "wb") as f:
    f.write(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
    )

# Sauvegarder la clé publique
with open("security/keys/librarian_public.pem", "wb") as f:
    f.write(
        public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
    )

print("Clés ECDSA générées avec succès.")
