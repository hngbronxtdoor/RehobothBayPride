# Rehoboth Bay Pride 2026 Website

Official site for the **9th Annual Rehoboth Bay Pride & Rainbow Raft Up** — Sunday, August 30, 2026, on the sandbar off Massey's Landing in Rehoboth Beach, Delaware (11 AM – 4 PM).

## Deployment Instructions

### Deploying to Netlify

1. **Sign up/Login to Netlify**
   - Go to [netlify.com](https://netlify.com)
   - Create an account or login

2. **Deploy the site**
   - Option A: Drag and drop
     - Simply drag the entire `rehoboth-bay-pride` folder to the Netlify dashboard
   
   - Option B: Git deployment
     - Push this folder to a GitHub repository
     - Connect your GitHub account to Netlify
     - Select the repository and deploy

3. **Configure domain (after deployment)**
   - In Netlify dashboard, go to "Domain settings"
   - Add your custom domain from GoDaddy

### Connecting GoDaddy Domain to Netlify

1. **In GoDaddy:**
   - Login to your GoDaddy account
   - Go to "My Products" → "Domains"
   - Click "DNS" for your domain

2. **Update DNS Records:**
   - Change the A record to point to: `75.2.60.5`
   - Add/update CNAME record: 
     - Name: `www`
     - Value: `[your-site-name].netlify.app`

3. **In Netlify:**
   - Go to "Domain settings"
   - Click "Add custom domain"
   - Enter your domain (e.g., `rehobothbaypride.com`)
   - Follow the verification steps

## Important Notes

- **Images**: Replace placeholder image references with actual images
- **Payment Integration**: The pass purchase buttons currently show alerts. You'll need to integrate with a payment processor (Stripe, PayPal, etc.)
- **Email Collection**: The newsletter form needs backend integration to store emails
- **Apple Wallet Passes**: You'll need to implement pass generation using PassKit or similar service

## File Structure

```
rehoboth-bay-pride/
├── index.html          # Main HTML file
├── styles.css          # All styling
├── script.js           # Interactive functionality
├── images/             # Image assets
└── passes/             # Apple Wallet passes
```

## Features

- Responsive design for all devices
- Smooth scrolling navigation
- Interactive gallery with lightbox
- Pass purchasing system (ready for payment integration)
- Newsletter signup
- Animated sections on scroll
- Mobile-friendly navigation menu

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers

## Performance Optimizations

- Google Fonts preconnect for faster loading
- Optimized CSS with CSS variables
- Intersection Observer for scroll animations
- Responsive images recommended

For questions or issues, please contact your web developer.