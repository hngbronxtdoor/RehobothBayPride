#!/bin/bash

# Create Apple Wallet Pass (.pkpass file)
# This script creates a signed pass package for Rehoboth Bay Pride 2025

echo "Creating Rehoboth Bay Pride 2025 Apple Wallet Pass..."

# Step 1: Create manifest.json with SHA1 hashes of all files
echo "Creating manifest.json..."

# Create manifest.json
cat > manifest.json << EOF
{
EOF

# Function to add file hash to manifest
add_to_manifest() {
    local file=$1
    local hash=$(openssl sha1 "$file" | awk '{print $2}')
    echo "  \"$file\": \"$hash\"," >> manifest.json
}

# Add all required files to manifest
add_to_manifest "pass.json"
add_to_manifest "icon.png"
add_to_manifest "icon@2x.png"
add_to_manifest "logo.png"
add_to_manifest "logo@2x.png"
add_to_manifest "background.png"
add_to_manifest "background@2x.png"

# Remove trailing comma and close JSON
sed -i '' -e '$ s/,$//' manifest.json
echo "}" >> manifest.json

echo "Manifest created."

# Step 2: Sign the manifest
echo "Signing manifest..."

# Check if we have a .p12 file (certificate with private key)
if [ -f "Certificates.p12" ]; then
    # Sign using the .p12 certificate
    openssl smime -sign -in manifest.json -out signature \
        -signer pass.cer -inkey Certificates.p12 \
        -certfile AppleWWDRCA.cer -binary -noattr -passin pass:
elif [ -f "pass.p12" ]; then
    # Alternative certificate name
    openssl smime -sign -in manifest.json -out signature \
        -signer pass.cer -inkey pass.p12 \
        -certfile AppleWWDRCA.cer -binary -noattr -passin pass:
else
    echo "ERROR: No .p12 certificate file found!"
    echo "Please ensure you have exported your certificate with private key as a .p12 file"
    echo ""
    echo "To export from Keychain Access:"
    echo "1. Open Keychain Access"
    echo "2. Find your Pass Type ID certificate"
    echo "3. Right-click and select 'Export'"
    echo "4. Save as .p12 format"
    echo "5. Place the .p12 file in this directory"
    exit 1
fi

# Step 3: Create the .pkpass file
echo "Creating .pkpass file..."

# Remove old pass if exists
rm -f rehoboth-pride-2025.pkpass

# Create the pass package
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

# Clean up temporary files
rm -f manifest.json signature

echo ""
echo "✅ Success! Created: rehoboth-pride-2025.pkpass"
echo ""
echo "Next steps:"
echo "1. Transfer the .pkpass file to your iPhone (email, AirDrop, etc.)"
echo "2. Open the file on your iPhone"
echo "3. Tap 'Add' to add to Apple Wallet"
echo ""
echo "The pass will appear in your Apple Wallet with:"
echo "- Event: Rehoboth Bay Pride 2025"
echo "- Date: August 24, 2025"
echo "- Location: Rehoboth Beach, DE"