#!/bin/bash

# Create and sign Apple Wallet Pass for Rehoboth Bay Pride 2026
echo "==================================="
echo "Creating Rehoboth Bay Pride Pass"
echo "==================================="

# Download Apple WWDR Certificate if not present
if [ ! -f "AppleWWDRCA.cer" ]; then
    echo "Downloading Apple WWDR Certificate..."
    curl -O https://developer.apple.com/certificationauthority/AppleWWDRCA.cer
fi

# Step 1: Create manifest.json
echo "Creating manifest.json..."

# Start manifest
echo '{' > manifest.json

# Add files to manifest with SHA1 hashes
for file in pass.json icon.png icon@2x.png logo.png logo@2x.png background.png background@2x.png; do
    if [ -f "$file" ]; then
        hash=$(openssl sha1 -binary "$file" | openssl base64)
        echo "  \"$file\": \"$hash\"," >> manifest.json
    fi
done

# Remove last comma and close JSON
sed -i '' -e '$ s/,$//' manifest.json
echo '}' >> manifest.json

echo "✓ Manifest created"

# Step 2: Sign the pass
echo ""
echo "Signing the pass..."
echo "Please enter your certificate password when prompted:"

# Create signature
openssl smime -sign -binary -signer pass.cer \
    -certfile AppleWWDRCA.cer \
    -inkey Certificates.p12 \
    -in manifest.json \
    -out signature \
    -outform DER

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Signing failed. Trying alternative method..."
    
    # Extract private key first
    echo "Extracting private key (you'll need to enter password twice)..."
    openssl pkcs12 -in Certificates.p12 -out temp_key.pem -nocerts -nodes
    
    if [ $? -eq 0 ]; then
        # Sign with extracted key
        openssl smime -sign -binary -signer pass.cer \
            -certfile AppleWWDRCA.cer \
            -inkey temp_key.pem \
            -in manifest.json \
            -out signature \
            -outform DER
        
        # Clean up temp key
        rm -f temp_key.pem
    else
        echo "❌ Failed to extract private key"
        rm -f manifest.json
        exit 1
    fi
fi

# Step 3: Create the .pkpass file
echo "Creating .pkpass file..."

# Remove old pass if exists
rm -f rehoboth-pride-2026.pkpass

# Create the pass
zip -q rehoboth-pride-2026.pkpass \
    pass.json \
    manifest.json \
    signature \
    icon.png \
    icon@2x.png \
    logo.png \
    logo@2x.png \
    background.png \
    background@2x.png

# Clean up
rm -f manifest.json signature

if [ -f "rehoboth-pride-2026.pkpass" ]; then
    echo ""
    echo "✅ SUCCESS! Created: rehoboth-pride-2026.pkpass"
    echo ""
    echo "File size: $(ls -lh rehoboth-pride-2026.pkpass | awk '{print $5}')"
    echo ""
    echo "Next steps:"
    echo "1. Transfer to iPhone via AirDrop, Email, or Messages"
    echo "2. Or upload to your website's passes folder"
    echo "3. Open on iPhone to add to Apple Wallet"
else
    echo "❌ Failed to create pass file"
fi