#!/bin/bash

# Sign Apple Wallet Pass
echo "Signing Rehoboth Bay Pride 2025 Pass..."

# Check for required files
echo "Checking for required files..."

if [ ! -f "pass.cer" ]; then
    echo "❌ pass.cer not found"
    exit 1
fi

# Download Apple WWDR Certificate if not present
if [ ! -f "AppleWWDRCA.cer" ]; then
    echo "Downloading Apple WWDR Certificate..."
    curl -O https://developer.apple.com/certificationauthority/AppleWWDRCA.cer
fi

# Look for private key in various formats
PRIVATE_KEY=""
if [ -f "Certificates.p12" ]; then
    PRIVATE_KEY="Certificates.p12"
elif [ -f "pass.p12" ]; then
    PRIVATE_KEY="pass.p12"
elif [ -f "pass.key" ]; then
    PRIVATE_KEY="pass.key"
elif [ -f "private.key" ]; then
    PRIVATE_KEY="private.key"
fi

if [ -z "$PRIVATE_KEY" ]; then
    echo ""
    echo "❌ Private key not found!"
    echo ""
    echo "To export your certificate with private key from Keychain Access:"
    echo "1. Open Keychain Access on your Mac"
    echo "2. In the login keychain, find 'Pass Type ID: pass.rehoboth-bay-25'"
    echo "3. Expand it to see the private key"
    echo "4. Select BOTH the certificate and private key"
    echo "5. Right-click and choose 'Export 2 Items...'"
    echo "6. Save as 'Certificates.p12' in this folder"
    echo "7. Set a password (you'll need it)"
    echo "8. Run this script again"
    exit 1
fi

echo "✓ Found private key: $PRIVATE_KEY"

# Create manifest.json
echo "Creating manifest..."
./create-pass.sh

# If .p12 file, we need the password
if [[ "$PRIVATE_KEY" == *.p12 ]]; then
    echo ""
    echo "Enter the password for your .p12 certificate:"
    read -s P12_PASSWORD
    
    # Extract private key from p12
    openssl pkcs12 -in "$PRIVATE_KEY" -nocerts -out temp_private.key -passin pass:"$P12_PASSWORD" -passout pass:temppass
    PRIVATE_KEY="temp_private.key"
fi

# Sign the manifest
echo "Signing manifest..."
openssl smime -sign -in manifest.json -out signature \
    -signer pass.cer -inkey "$PRIVATE_KEY" \
    -certfile AppleWWDRCA.cer -binary -noattr

# Create the signed .pkpass
echo "Creating signed .pkpass..."
zip -q rehoboth-pride-2025.pkpass \
    pass.json \
    manifest.json \
    signature \
    icon.png \
    icon@2x.png \
    logo.png \
    logo@2x.png \
    background.png \
    background@2x.png

# Cleanup
rm -f manifest.json signature temp_private.key

echo ""
echo "✅ Success! Created signed pass: rehoboth-pride-2025.pkpass"
echo ""
echo "Transfer to your iPhone via:"
echo "- AirDrop"
echo "- Email" 
echo "- Messages"
echo "- Upload to your website"