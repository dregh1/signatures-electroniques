from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

# Génération de la clé privée RSA (2048 bits)
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Sauvegarde de la clé privée dans un fichier PEM
with open("mitm_private_key.pem", "wb") as f:
    f.write(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()  # ou utilisez un mot de passe ici
        )
    )

# Extraire et sauvegarder la clé publique
public_key = private_key.public_key()
with open("mitm_public_key.pem", "wb") as f:
    f.write(
        public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
    )

print("✅ Clés RSA générées : mitm_private_key.pem et mitm_public_key.pem")

