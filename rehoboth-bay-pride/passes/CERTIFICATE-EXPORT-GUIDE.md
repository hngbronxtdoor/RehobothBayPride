# Certificate Export Guide for Apple Wallet Pass

## Step-by-Step Certificate Export from Keychain Access

### 1. Open Keychain Access
- Press `Cmd + Space` and type "Keychain Access"
- Open the Keychain Access application

### 2. Find Your Pass Certificate
- In the left sidebar, make sure "login" keychain is selected
- In the search box (top right), type: `pass.rehoboth-bay-25`
- You should see "Pass Type ID: pass.rehoboth-bay-25"

### 3. Export Certificate with Private Key
- Click the arrow next to the certificate to expand it
- You should see a private key underneath
- **IMPORTANT**: Hold `Cmd` and click BOTH:
  - The certificate (Pass Type ID: pass.rehoboth-bay-25)
  - The private key below it
- Right-click on the selected items
- Choose "Export 2 Items..."

### 4. Save the Certificate
- Name: `Certificates.p12`
- Location: Save to `/Users/lucasricardo/RBpride.com/rehoboth-bay-pride/passes/`
- File Format: Personal Information Exchange (.p12)
- Click "Save"

### 5. Set a Password
- Enter a password (remember it!)
- Verify the password
- Click "OK"

### 6. Authenticate
- Enter your Mac login password when prompted
- Click "Allow"

## After Export

Once you have `Certificates.p12` in the passes folder, run:

```bash
cd /Users/lucasricardo/RBpride.com/rehoboth-bay-pride/passes
./sign-pass.sh
```

Enter your .p12 password when prompted, and it will create a signed pass!