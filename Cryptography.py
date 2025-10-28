import hashlib

# Function to create a digital signature
def create_signature(message, private_key):
    data = message + private_key
    return hashlib.sha256(data.encode()).hexdigest()

# Function to verify the digital signature
def verify_signature(message, signature, public_key):
    data = message + public_key
    check = hashlib.sha256(data.encode()).hexdigest()
    return check == signature

# ---- MAIN PROGRAM ----
print("=== Secure File Transfer with Digital Signature ===")

# Sender side
message = "This is a secret file content."
private_key = "my_private_key"

# Sender creates a signature
signature = create_signature(message, private_key)
print("\nSender Side:")
print("Message:", message)
print("Generated Signature:", signature)

# Transfer simulated (message + signature sent)
print("\n--- File Transferred ---\n")


public_key = "my_private_key"  # Same for demo purpose
print("Receiver Side:")
print("Received Message:", message)
print("Received Signature:", signature)


if verify_signature(message, signature, public_key):
    print("✅ Signature Verified. File is Authentic.")
else:
    print("❌ Verification Failed. File may be altered!")
