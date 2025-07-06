#!/bin/bash

echo "Manual Apple Wallet Pass Creation"
echo "================================="
echo ""
echo "This script will guide you through the process step by step."
echo ""

# Step 1: Check for Apple WWDR Certificate
if [ ! -f "AppleWWDRCA.cer" ]; then
    echo "Downloading Apple WWDR Certificate..."
    curl -O https://developer.apple.com/certificationauthority/AppleWWDRCA.cer
fi

# Step 2: Extract private key manually
echo "Step 1: Extract your private key"
echo "--------------------------------"
echo "Run this command and enter your certificate password:"
echo ""
echo "openssl pkcs12 -in Certificates.p12 -out private_key.pem -nocerts -nodes"
echo ""
echo "Press Enter after you've run the command successfully..."
read

if [ ! -f "private_key.pem" ]; then
    echo "❌ private_key.pem not found. Please run the command above first."
    exit 1
fi

# Step 3: Create manifest
echo ""
echo "Step 2: Creating manifest..."
echo "----------------------------"

# Create manifest with proper SHA1 hashes
cat > create_manifest.py << 'EOF'
#!/usr/bin/env python3
import json
import hashlib
import os

manifest = {}
files = ['pass.json', 'icon.png', 'icon@2x.png', 'logo.png', 'logo@2x.png', 'background.png', 'background@2x.png']

for filename in files:
    if os.path.exists(filename):
        with open(filename, 'rb') as f:
            manifest[filename] = hashlib.sha1(f.read()).hexdigest()

with open('manifest.json', 'w') as f:
    json.dump(manifest, f, indent=2)

print("✓ Manifest created successfully")
EOF

python3 create_manifest.py
rm create_manifest.py

# Step 4: Sign the manifest
echo ""
echo "Step 3: Signing manifest..."
echo "---------------------------"

openssl smime -sign -signer pass.cer -inkey private_key.pem \
    -certfile AppleWWDRCA.cer -in manifest.json -out signature \
    -outform der -binary

if [ $? -eq 0 ]; then
    echo "✓ Signature created successfully"
else
    echo "❌ Signing failed"
    exit 1
fi

# Step 5: Create the pass
echo ""
echo "Step 4: Creating .pkpass file..."
echo "--------------------------------"

rm -f rehoboth-pride-2025.pkpass

zip -q rehoboth-pride-2025.pkpass \
    pass.json manifest.json signature \
    icon.png icon@2x.png \
    logo.png logo@2x.png \
    background.png background@2x.png

# Clean up
rm -f manifest.json signature private_key.pem

echo ""
echo "✅ SUCCESS! Created: rehoboth-pride-2025.pkpass"
echo ""
ls -lh rehoboth-pride-2025.pkpass
echo ""
echo "The pass is ready to use!"
echo "- AirDrop it to your iPhone"
echo "- Email it as an attachment"
echo "- Upload to your website"