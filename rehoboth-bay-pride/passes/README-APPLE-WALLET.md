# Creating the Apple Wallet Pass for Rehoboth Bay Pride

## Pass Information
- **Pass Type ID**: `pass.rehoboth-bay-25`
- **Pass Name**: Rehoboth Bay Pride Pass

## Required Steps

### 1. Apple Developer Account Setup
1. Sign in to [Apple Developer](https://developer.apple.com)
2. Go to Certificates, Identifiers & Profiles
3. Create a Pass Type ID with identifier: `pass.rehoboth-bay-25`
4. Generate a Pass Type ID certificate

### 2. Required Files
Create these files in your pass package:

- `pass.json` - Pass structure and content (already created)
- `icon.png` - 58x58px icon
- `icon@2x.png` - 116x116px icon for retina
- `logo.png` - 320x100px max logo
- `logo@2x.png` - 640x200px max logo for retina
- `background.png` - 360x440px (optional)
- `background@2x.png` - 720x880px (optional)

### 3. Image Specifications
- Use PNG format
- No transparency for background images
- Pride rainbow colors recommended
- Logo should say "Rehoboth Bay Pride"

### 4. Creating the .pkpass File

#### Option A: Use a Pass Generator Service
- [PassKit](https://passkit.com)
- [PassSlot](https://www.passslot.com)
- [Passcreator](https://www.passcreator.com)

#### Option B: Manual Creation
1. Update `pass.json` with your Team ID
2. Create manifest.json listing all files and their SHA-1 hashes
3. Sign the manifest with your certificate
4. Zip all files together
5. Rename .zip to .pkpass

### 5. Integration with Website

Update the JavaScript function in `script.js`:

```javascript
function addToWallet() {
    const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) && !window.MSStream;
    
    if (isIOS) {
        window.location.href = '/passes/rehoboth-pride-2026.pkpass';
    } else {
        alert('Apple Wallet is only available on iOS devices...');
    }
}
```

### 6. Server Configuration
- Serve .pkpass files with MIME type: `application/vnd.apple.pkpass`
- Add to your server config or .htaccess:
  ```
  AddType application/vnd.apple.pkpass .pkpass
  ```

## Pass Features to Implement
- Location-based notifications when near Rehoboth Beach
- Dynamic updates for schedule changes
- Personalization with attendee names
- Different pass designs for VIP levels

## Testing
1. Test on real iOS device (not simulator)
2. Verify pass appears in Wallet app
3. Check location notifications work
4. Test QR code scanning

## Support
For technical implementation help:
- [Apple Wallet Developer Guide](https://developer.apple.com/wallet/)
- [PassKit Documentation](https://developer.apple.com/documentation/passkit)

Remember to replace "YOUR_TEAM_ID" in pass.json with your actual Apple Developer Team ID!