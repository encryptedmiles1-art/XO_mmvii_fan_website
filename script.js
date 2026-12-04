// XO WORLD — small scroll effects, no libraries needed.

const revealElements = document.querySelectorAll(
    ".hero-inner, .era-content, .artwork-frame, .about-section > *"
);

// Reveal elements as they enter the screen.
const revealObserver = new IntersectionObserver(
    (entries, observer) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add("is-visible");
                observer.unobserve(entry.target);
            }
        });
    },
    {
        threshold: 0.12
    }
);

revealElements.forEach((element) => {
    element.classList.add("reveal");
    revealObserver.observe(element);
});

// Highlight the navigation link for the section currently on screen.
const pageSections = document.querySelectorAll("main section[id]");
const navLinks = document.querySelectorAll(".site-header nav a");

const sectionObserver = new IntersectionObserver(
    (entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                navLinks.forEach((link) => {
                    const isCurrentSection =
                        link.getAttribute("href") === "#" + entry.target.id;

                    link.classList.toggle("is-active", isCurrentSection);
                });
            }
        });
    },
    {
        rootMargin: "-35% 0px -55% 0px"
    }
);

pageSections.forEach((section) => {
    sectionObserver.observe(section);
});
