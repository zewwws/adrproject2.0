

// running-text.js
document.addEventListener('DOMContentLoaded', function () {
    // Snowflake Script 
    const snowfallSwitch = document.getElementById("snowfall-switch");
    const snowflakes = document.querySelectorAll(".snowflake");

    function toggleSnowfall() {
        const displayValue = snowfallSwitch.checked ? "block" : "none";

        snowflakes.forEach((snowflake) => {
            snowflake.style.display = displayValue;
        });
    }
    // Initial toggle
    toggleSnowfall();
    snowfallSwitch.addEventListener("change", toggleSnowfall)

    //2
    const taglineElement = document.getElementById('changing-tagline');
    const taglines = [
        'Organismo di mediazione n. 921 (Reg.O.M. Ministero della Giustizia)',
        'PSRD - Prestatore servizio risoluzione dispute sui nomi a dominio',
        'Ente di formazione n. 390 (Reg.E.F. Ministero della Giustizia)',
        // Add more taglines as needed
    ];
    let currentIndex = 0;


    function changeTagline() {
        const currentText = taglines[currentIndex];
        const span = document.createElement('span');
        span.textContent = currentText;
        span.style.opacity = 0; // Start with opacity 0
        taglineElement.innerHTML = ''; // Clear existing content
        taglineElement.appendChild(span);

        // Use requestAnimationFrame for smoother animations
        requestAnimationFrame(() => {
            // Trigger fade-in with opacity 1 over a longer duration
            span.style.transition = 'opacity 2s'; // Adjust the transition duration
            span.style.opacity = 1;

            // After fading in, wait for a delay and then start fading out
            setTimeout(() => {
                // Trigger fade-out with opacity 0
                span.style.opacity = 0;

                // After fading out, reset the transition and recursively call changeTagline for the next tagline
                setTimeout(() => {
                    span.style.transition = ''; // Reset the transition
                    currentIndex = (currentIndex + 1) % taglines.length;
                    changeTagline();
                }, 100); // Adjust delay before next fade-in (milliseconds)
            }, 2000); // Adjust delay before fade-out (milliseconds)
        });
    }

    // Start the fade-in and fade-out effect
    changeTagline();
});




// burger-menu.js
document.addEventListener('DOMContentLoaded', function () {
    const burgerMenu = document.getElementById('burger-menu');
    const sideNavigation = document.getElementById('side-navigation');
    const closeIcon = document.getElementById('close-icon');

    burgerMenu.addEventListener('click', function () {
        sideNavigation.style.right = '0'; // Change left to right
        closeIcon.style.display = 'block';
        burgerMenu.style.display = 'block';
    });

    closeIcon.addEventListener('click', function () {
        sideNavigation.style.right = '-100%'; // Change left to right
        closeIcon.style.display = 'none';
        burgerMenu.style.display = 'block';
    });

    // Handle responsiveness
    window.addEventListener('resize', function () {
        if (window.innerWidth > 768) {
            sideNavigation.style.right = '-100%'; // Change left to right
            closeIcon.style.display = 'none';
            burgerMenu.style.display = 'block';
        } else {
            burgerMenu.style.display = 'block';
        }
    });
});

const items = document.querySelectorAll('.carousel-item');

items.forEach(item => {
  item.addEventListener('mouseenter', () => {
    items.forEach(i => {
      if (i !== item) {
        i.style.opacity = '0.5'; // dim other items
      } else {
        i.style.opacity = '1'; // keep hovered item bright
      }
    });
  });

  item.addEventListener('mouseleave', () => {
    items.forEach(i => i.style.opacity = '1'); // reset all
  });
});





