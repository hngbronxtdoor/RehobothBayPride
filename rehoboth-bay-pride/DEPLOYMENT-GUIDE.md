# Deployment Guide - Apple Wallet Pass Integration

> **2026 update:** The pass content (`passes/pass.json`) and an `rehoboth-pride-2026-unsigned.pkpass`
> are already updated for the 8th Annual event (Sunday, August 30, 2026). The unsigned file works on the
> iOS Simulator but **will not install on real iPhones** — you must produce a signed
> `rehoboth-pride-2026.pkpass` with your Pass Type ID certificate before going live (see Step 1).
> The website's "Add to Apple Wallet" button links to `/passes/rehoboth-pride-2026.pkpass`, so deploy the
> signed file under that name.

## Prerequisites
1. Signed .pkpass file (rehoboth-pride-2026.pkpass)
2. Website deployed on Netlify

## Step 1: Prepare the Pass File

Export your Pass Type ID certificate + private key from Keychain Access as `Certificates.p12`
(see `passes/CERTIFICATE-EXPORT-GUIDE.md`), then create your signed pass:
```bash
cd passes
./sign-pass.sh
# This creates: rehoboth-pride-2026.pkpass
```

## Step 2: Configure Netlify Headers

Create a file called `_headers` in your main directory:

```
/passes/*.pkpass
  Content-Type: application/vnd.apple.pkpass
  Cache-Control: no-cache
```

This ensures the pass is served with the correct MIME type.

## Step 3: Update File Structure

Your site structure should be:
```
rehoboth-bay-pride/
├── index.html
├── styles.css
├── script.js
├── _headers              (new)
├── images/
│   └── (all images)
└── passes/
    └── rehoboth-pride-2026.pkpass
```

## Step 4: Deploy to Netlify

### Option A: Drag and Drop
1. Include the signed .pkpass file in passes folder
2. Drag entire `rehoboth-bay-pride` folder to Netlify

### Option B: Git Deploy
1. Add to git (including .pkpass file):
   ```bash
   git add .
   git commit -m "Add Apple Wallet pass"
   git push
   ```

## Step 5: Test the Integration

### On iPhone:
1. Visit your website
2. Scroll to "Get Your Digital Pass" section
3. Tap "Add to Apple Wallet"
4. Pass should download and open
5. Tap "Add" to add to Wallet

### On Desktop:
1. Click "Add to Apple Wallet"
2. See helpful modal explaining iOS requirement

## Step 6: Verify Pass Delivery

Check that:
- [ ] Pass downloads on iPhone
- [ ] Pass opens in Apple Wallet
- [ ] All images display correctly
- [ ] Pass information is correct
- [ ] Location trigger works near Rehoboth Beach

## Troubleshooting

### Pass Won't Download
- Check _headers file is deployed
- Verify file path is correct: `/passes/rehoboth-pride-2026.pkpass`
- Check browser console for errors

### Pass Won't Open
- Ensure pass is properly signed
- Verify Team ID is correct: XYRMZSGC7F
- Check pass.json for syntax errors

### Images Missing
- Verify all PNG files are in the .pkpass
- Check image file names match exactly

## Alternative Distribution Methods

### Email
- Attach .pkpass file to email
- Send to attendees

### QR Code
Create QR code linking to:
`https://yourdomain.com/passes/rehoboth-pride-2026.pkpass`

### Direct Download Link
Add a backup download link:
```html
<a href="/passes/rehoboth-pride-2026.pkpass" download>
  Download Pass Directly
</a>
```

## Security Considerations

- Keep your .p12 certificate secure
- Don't commit private keys to git
- Use HTTPS for pass delivery
- Consider pass updates for event changes

## Pass Updates

To update passes after distribution:
1. Update pass.json with new info
2. Increment serialNumber
3. Re-sign the pass
4. Deploy updated version
5. Users get automatic updates