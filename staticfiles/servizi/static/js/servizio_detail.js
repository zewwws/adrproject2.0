document.addEventListener('DOMContentLoaded', function () {
    tabContents.forEach(content => {
    content.classList.remove('active');
    });

    const tabs = document.querySelectorAll('.tabs .tab');
    const tabContents = document.querySelectorAll('.tab-contents .tab-content');

    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            const tabId = tab.getAttribute('data-tab');

            // Hide all tab contents
            tabContents.forEach(content => {
                content.classList.remove('active');
            });

            // Remove the 'selected' class from all tabs
            tabs.forEach(t => {
                t.classList.remove('selected');
            });

            // Show the selected tab content
            const selectedTabContent = document.getElementById('content-' + tabId);
            if (selectedTabContent) {
                selectedTabContent.classList.add('active');

                // Update the URL with the tab label
                const newUrl = window.location.href.split('#')[0] + '#' + tab.innerText.toLowerCase();
                history.pushState(null, null, newUrl);
            }

            // Add the 'selected' class to the clicked tab
            tab.classList.add('selected');
        });
    });

    // Simulate a click on the tab based on the fragment identifier in the URL
    const fragmentId = window.location.hash.substr(1);
    const correspondingTab = document.querySelector('.tab[data-tab="' + fragmentId + '"]');
    if (correspondingTab) {
        correspondingTab.click();
    } else if (tabs.length > 0) {
        tabs[0].click();
    }
});