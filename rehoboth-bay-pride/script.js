// Rehoboth Bay Pride JavaScript

// Mobile Navigation Toggle
const navToggle = document.querySelector('.nav-toggle');
const navMenu = document.querySelector('.nav-menu');

navToggle.addEventListener('click', () => {
    navMenu.classList.toggle('active');
    
    // Animate hamburger menu
    const spans = navToggle.querySelectorAll('span');
    spans[0].style.transform = navMenu.classList.contains('active') ? 'rotate(45deg) translateY(8px)' : '';
    spans[1].style.opacity = navMenu.classList.contains('active') ? '0' : '1';
    spans[2].style.transform = navMenu.classList.contains('active') ? 'rotate(-45deg) translateY(-8px)' : '';
});

// Close mobile menu when clicking a link
const navLinks = document.querySelectorAll('.nav-menu a');
navLinks.forEach(link => {
    link.addEventListener('click', () => {
        navMenu.classList.remove('active');
    });
});

// Smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Navbar scroll effect
let lastScroll = 0;
window.addEventListener('scroll', () => {
    const navbar = document.querySelector('.navbar');
    const currentScroll = window.pageYOffset;
    
    if (currentScroll > 100) {
        navbar.style.boxShadow = '0 4px 20px rgba(0,0,0,0.1)';
    } else {
        navbar.style.boxShadow = '0 4px 6px rgba(0,0,0,0.1)';
    }
    
    lastScroll = currentScroll;
});

// Add to Apple Wallet function
function addToWallet() {
    // Check if the device supports Apple Wallet
    const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) && !window.MSStream;
    
    if (isIOS) {
        // Show loading message
        const button = event.target;
        const originalText = button.innerHTML;
        button.innerHTML = '⏳ Downloading...';
        button.disabled = true;
        
        // Download the .pkpass file
        window.location.href = '/passes/rehoboth-pride-2026.pkpass';
        
        // Reset button after delay
        setTimeout(() => {
            button.innerHTML = originalText;
            button.disabled = false;
        }, 3000);
        
    } else {
        // For non-iOS devices, show a modal with QR code option
        showWalletModal();
    }
}

// Show modal for non-iOS devices
function showWalletModal() {
    const modal = document.createElement('div');
    modal.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0,0,0,0.8);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 10000;
    `;
    
    const content = document.createElement('div');
    content.style.cssText = `
        background: white;
        padding: 2rem;
        border-radius: 20px;
        max-width: 400px;
        text-align: center;
    `;
    
    content.innerHTML = `
        <h3 style="color: #7928CA; margin-bottom: 1rem;">Apple Wallet Pass</h3>
        <p style="margin-bottom: 1.5rem;">Apple Wallet is only available on iOS devices.</p>
        <div style="background: #f5f5f5; padding: 1rem; border-radius: 10px; margin-bottom: 1.5rem;">
            <p style="font-weight: bold; margin-bottom: 0.5rem;">Access from iPhone:</p>
            <p style="font-size: 0.9rem; color: #666;">Visit this page on your iPhone, iPad, or iPod Touch to add the pass to Apple Wallet.</p>
        </div>
        <button onclick="this.closest('[style*=fixed]').remove()" style="
            background: #7928CA;
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 50px;
            font-size: 1rem;
            cursor: pointer;
        ">Got it!</button>
    `;
    
    modal.appendChild(content);
    document.body.appendChild(modal);
    
    // Close on background click
    modal.addEventListener('click', (e) => {
        if (e.target === modal) modal.remove();
    });
}

// Newsletter form submission
const contactForm = document.querySelector('.contact-form');
contactForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const email = e.target.querySelector('input[type="email"]').value;
    
    // Here you would send the email to your backend
    alert(`Thank you for subscribing with email: ${email}`);
    
    // Clear the form
    e.target.reset();
});

// Gallery lightbox effect (basic implementation)
const galleryItems = document.querySelectorAll('.gallery-item');
galleryItems.forEach((item, index) => {
    item.addEventListener('click', () => {
        // Create lightbox
        const lightbox = document.createElement('div');
        lightbox.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.9);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 9999;
            cursor: pointer;
        `;
        
        const img = document.createElement('img');
        img.src = item.querySelector('img').src;
        img.style.cssText = `
            max-width: 90%;
            max-height: 90%;
            object-fit: contain;
        `;
        
        lightbox.appendChild(img);
        document.body.appendChild(lightbox);
        
        // Close on click
        lightbox.addEventListener('click', () => {
            document.body.removeChild(lightbox);
        });
    });
});

// Merchandise cart functionality (basic)
let cart = [];

document.querySelectorAll('.merch-item .btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
        const merchItem = e.target.closest('.merch-item');
        const itemName = merchItem.querySelector('h3').textContent;
        const itemPrice = merchItem.querySelector('.price').textContent;
        
        cart.push({ name: itemName, price: itemPrice });
        
        // Show cart count
        updateCartCount();
        
        // Animate button
        btn.textContent = 'Added!';
        btn.style.background = '#28a745';
        
        setTimeout(() => {
            btn.textContent = 'Add to Cart';
            btn.style.background = '';
        }, 2000);
    });
});

function updateCartCount() {
    // You would update a cart icon with the count here
    console.log(`Cart has ${cart.length} items`);
}

// Intersection Observer for animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe sections for fade-in animation
document.querySelectorAll('section').forEach(section => {
    section.style.opacity = '0';
    section.style.transform = 'translateY(20px)';
    section.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(section);
});

// Pride flag animation on logo hover
const navBrand = document.querySelector('.nav-brand h1');
navBrand.addEventListener('mouseenter', () => {
    navBrand.style.transform = 'scale(1.05)';
});

navBrand.addEventListener('mouseleave', () => {
    navBrand.style.transform = 'scale(1)';
});

// Countdown timer to the 9th Annual Rehoboth Bay Pride (Sun, Aug 30, 2026, 11 AM)
const eventDate = new Date('August 30, 2026 11:00:00').getTime();
const eventEnd = new Date('August 30, 2026 16:00:00').getTime();
const countdownEl = document.getElementById('countdown');

function renderCountdownUnit(value, label) {
    return `<div class="count-unit"><span class="count-number">${value}</span><span class="count-label">${label}</span></div>`;
}

function updateCountdown() {
    if (!countdownEl) return;
    const now = new Date().getTime();
    const distance = eventDate - now;

    if (distance > 0) {
        const days = Math.floor(distance / (1000 * 60 * 60 * 24));
        const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
        const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
        const seconds = Math.floor((distance % (1000 * 60)) / 1000);

        countdownEl.innerHTML =
            renderCountdownUnit(days, 'Days') +
            renderCountdownUnit(hours, 'Hours') +
            renderCountdownUnit(minutes, 'Mins') +
            renderCountdownUnit(seconds, 'Secs');
    } else if (now <= eventEnd) {
        countdownEl.innerHTML = '<span class="countdown-live">🌈 It\'s Pride Day on the Bay! 🛟</span>';
    } else {
        countdownEl.innerHTML = '<span class="countdown-live">See you next year! 🌈</span>';
    }
}

// Update countdown every second
updateCountdown();
setInterval(updateCountdown, 1000);

// Confetti effect
function createConfetti() {
    const confettiColors = ['#e40303', '#ff8c00', '#ffed00', '#008026', '#24408e', '#732982'];
    const confettiContainer = document.createElement('div');
    confettiContainer.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: 9999;
    `;
    document.body.appendChild(confettiContainer);

    for (let i = 0; i < 50; i++) {
        const confetti = document.createElement('div');
        const size = Math.random() * 10 + 5;
        const color = confettiColors[Math.floor(Math.random() * confettiColors.length)];
        const left = Math.random() * 100;
        const animationDelay = Math.random() * 3;
        const animationDuration = Math.random() * 3 + 2;
        
        confetti.style.cssText = `
            position: absolute;
            left: ${left}%;
            top: -10px;
            width: ${size}px;
            height: ${size}px;
            background: ${color};
            animation: confetti-fall ${animationDuration}s linear ${animationDelay}s;
        `;
        
        confettiContainer.appendChild(confetti);
    }

    setTimeout(() => {
        document.body.removeChild(confettiContainer);
    }, 5000);
}

// Add confetti to hero buttons
document.querySelectorAll('.hero-buttons .btn').forEach(btn => {
    btn.addEventListener('click', createConfetti);
});

// Add rainbow hover effect to section titles
document.querySelectorAll('.section-title').forEach(title => {
    title.addEventListener('mouseenter', function() {
        this.style.animation = 'rainbow-text 2s linear infinite';
    });
    title.addEventListener('mouseleave', function() {
        this.style.animation = '';
    });
});

// Parallax effect
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const parallaxElements = document.querySelectorAll('.hero-image img, .pass-preview');
    
    parallaxElements.forEach(element => {
        const speed = element.dataset.speed || 0.5;
        element.style.transform = `translateY(${scrolled * speed}px)`;
    });
});

// Add sparkle effect on hover
function addSparkle(element) {
    const sparkle = document.createElement('span');
    sparkle.style.cssText = `
        position: absolute;
        width: 4px;
        height: 4px;
        background: white;
        border-radius: 50%;
        pointer-events: none;
        animation: sparkle 1s ease-out;
    `;
    
    const rect = element.getBoundingClientRect();
    sparkle.style.left = Math.random() * rect.width + 'px';
    sparkle.style.top = Math.random() * rect.height + 'px';
    
    element.style.position = 'relative';
    element.appendChild(sparkle);
    
    setTimeout(() => sparkle.remove(), 1000);
}

// Add sparkles to buttons
document.querySelectorAll('.btn').forEach(btn => {
    btn.addEventListener('mouseenter', () => {
        setInterval(() => addSparkle(btn), 200);
    });
});