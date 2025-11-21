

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



document.addEventListener('DOMContentLoaded', function () {
  const burgerMenu = document.getElementById('burger-menu');
  const sideMenu = document.getElementById('side-menu');
  const menuClose = document.getElementById('menu-close');
  const switchContainer = document.querySelector('.switch-container'); // may be null

  function setSwitchZIndex(forOpen) {
    if (!switchContainer) return;                  // guard
    switchContainer.style.zIndex = forOpen ? '1' : '999';
  }

  function toggleMenu() {
    const isOpen = sideMenu.classList.toggle('open');
    burgerMenu.classList.toggle('active');
    setSwitchZIndex(isOpen);
  }

  burgerMenu.addEventListener('click', toggleMenu);
  if (menuClose) menuClose.addEventListener('click', toggleMenu);

  // close on outside click
  document.addEventListener('click', (e) => {
    if (!sideMenu.classList.contains('open')) return;
    if (!sideMenu.contains(e.target) && !burgerMenu.contains(e.target)) {
      sideMenu.classList.remove('open');
      burgerMenu.classList.remove('active');
      setSwitchZIndex(false);
    }
  });
});

