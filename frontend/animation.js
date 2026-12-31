const cards = document.querySelectorAll(
    ".section-heading, .about-card, .education-card, .info-card, .skill-card, .project-card"
);

const reducedMotion = window.matchMedia(
    "(prefers-reduced-motion: reduce)"
).matches;

if ("IntersectionObserver" in window && !reducedMotion) {

    const observer = new IntersectionObserver((entries) => {

        entries.forEach((entry) => {

            if (entry.isIntersecting) {
                entry.target.classList.add("is-visible");
                observer.unobserve(entry.target);
            }

        });

    }, { threshold: 0.1 });

    cards.forEach((card) => {
        card.classList.add("reveal-ready");
        observer.observe(card);
    });

}